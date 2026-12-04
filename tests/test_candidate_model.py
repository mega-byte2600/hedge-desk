"""E5 (ADR-0009): the reference model block on premium candidates. Deterministic, hermetic.

The block must (1) match the engine exactly, (2) use the seller's sign, (3) fail closed per part,
and (4) never change the premium score or eligibility.
"""
import copy
import math
import random
import unittest

from hedge_desk import premium_score as PS
from hedge_desk.options import bsm, bsm_pde
from hedge_desk.options.candidate_model import model_reference

SPOT, K, DTE, IV, R, Q = 500.0, 450.0, 35, 0.18, 0.043, 0.012


class GreeksAndSign(unittest.TestCase):
    def test_short_put_greeks_match_engine_with_seller_sign(self):
        m = model_reference(SPOT, K, False, DTE, IV, R, Q)
        g = bsm.greeks(SPOT, K, DTE / 365, R, IV, "put", Q)
        gb = m["greeks"]
        self.assertEqual(gb["reason"], "OK")
        self.assertAlmostEqual(gb["theta_per_day_usd"], round(-g.theta / 365 * 100, 2))
        self.assertGreater(gb["theta_per_day_usd"], 0)            # seller collects decay
        self.assertAlmostEqual(gb["delta_shares"], round(-g.delta * 100, 2))
        self.assertGreater(gb["delta_shares"], 0)                 # short put is long delta
        self.assertLess(gb["gamma_shares_per_dollar"], 0)         # short gamma
        self.assertLess(gb["vega_per_vol_point_usd"], 0)          # short vega
        self.assertLess(abs(gb["pde_residual"]), 1e-9)

    def test_short_call_is_short_delta(self):
        m = model_reference(SPOT, 550.0, True, DTE, 0.15, R, Q)
        self.assertLess(m["greeks"]["delta_shares"], 0)
        self.assertEqual(m["assignment"]["reason"], "NOT_APPLICABLE_CALL")


class Assignment(unittest.TestCase):
    def test_matches_a_fine_grid(self):
        a = model_reference(SPOT, K, False, DTE, IV, R, Q)["assignment"]
        fine = bsm_pde.assignment_risk(SPOT, K, DTE / 365, R, IV, Q, n_space=400, n_time=400)
        self.assertEqual(a["reason"], "OK")
        self.assertAlmostEqual(a["exercise_boundary_today"], fine["exercise_boundary_today"],
                               delta=0.5)
        self.assertAlmostEqual(a["early_exercise_premium"], fine["early_exercise_premium"],
                               delta=2e-4)
        self.assertIn("not a forecast", a["note"])


class FailClosed(unittest.TestCase):
    def test_missing_iv_blocks_greeks_and_assignment_only(self):
        m = model_reference(SPOT, K, False, DTE, None, R, Q, realized_vol_annual=0.15)
        self.assertEqual(m["greeks"]["reason"], "IV_UNAVAILABLE")
        self.assertEqual(m["assignment"]["reason"], "IV_UNAVAILABLE")
        self.assertEqual(m["iv_vs_realized"]["reason"], "IV_OR_RV_UNAVAILABLE")
        self.assertEqual(m["reason"], "OK")

    def test_invalid_inputs(self):
        for bad in ((0, K, DTE), (SPOT, -1, DTE), (SPOT, K, 0), (float("nan"), K, DTE),
                    (True, K, DTE)):
            self.assertEqual(model_reference(*bad, False, IV)["reason"], "INVALID_INPUT")

    def test_short_history_says_so(self):
        m = model_reference(SPOT, K, False, DTE, IV, R, Q, closes=[500.0] * 64)
        self.assertEqual(m["model_risk"]["reason"], "INSUFFICIENT_HISTORY")
        self.assertIn("63 available", m["model_risk"]["note"])

    def test_always_reference_only(self):
        m = model_reference(SPOT, K, False, DTE, IV, R, Q)
        self.assertEqual(m["basis"], "REFERENCE_ONLY_DELAYED_DATA")
        self.assertIs(m["trade_authorized"], False)
        self.assertIs(m["affects_score"], False)


class ModelRiskWired(unittest.TestCase):
    def test_full_history_gives_a_verdict(self):
        rng = random.Random(4)
        closes = [500.0]
        for _ in range(1000):          # a 24-day horizon needs ~30 x 24 windows (3 years)
            closes.append(closes[-1] * math.exp(rng.gauss(-0.5 * 0.18 ** 2 / 252, 0.18 / math.sqrt(252))))
        mr = model_reference(closes[-1], closes[-1] * 0.9, False, DTE, IV, R, Q,
                             closes=closes)["model_risk"]
        self.assertEqual(mr["reason"], "OK")
        self.assertIn(mr["verdict"], ("CONSISTENT", "UNDERSTATES", "OVERSTATES"))
        self.assertEqual(mr["horizon_trading_days"], round(DTE * 252 / 365))


class ScoreUntouched(unittest.TestCase):
    def chain(self):
        return {"symbol": "SPY", "underlying_bid": "499.9", "underlying_ask": "500.1",
                "income_structures": [
                    {"contract_id": "SPY270108P00450000--SPY270108P00445000",
                     "days_to_expiration": 35, "net_credit": "0.95", "maximum_loss": "4.05",
                     "short_leg_iv": 0.18},
                    {"contract_id": "SPY270108C00550000--SPY270108C00555000",
                     "days_to_expiration": 35, "net_credit": "0.40", "maximum_loss": "4.60",
                     "short_leg_iv": 0.13},
                    {"contract_id": "garbage", "days_to_expiration": 35, "net_credit": "1",
                     "maximum_loss": "4"}]}

    def test_score_and_order_identical_with_the_block(self):
        chain = self.chain()
        before = copy.deepcopy(chain)
        out = PS.rank_chain_income(chain, 0.14, R, None, 0.17)
        self.assertEqual(chain, before)                           # input not mutated
        for row in out["income_structures"]:
            expected = PS.score_structure(dict(row, model=None), 500.0, 0.14, R,
                                          PS.DEFAULT_DIVIDEND_YIELD["SPY"], 0.17)
            self.assertEqual(row["premium"], expected)
            self.assertIn("model", row)
        reasons = {r["contract_id"]: r["model"]["reason"] for r in out["income_structures"]}
        self.assertEqual(reasons["garbage"], "SHORT_LEG_UNPARSEABLE")
        put = next(r for r in out["income_structures"] if r["contract_id"].startswith("SPY270108P"))
        self.assertEqual(put["model"]["greeks"]["reason"], "OK")
        self.assertEqual(put["model"]["assignment"]["reason"], "OK")


if __name__ == "__main__":
    unittest.main()
