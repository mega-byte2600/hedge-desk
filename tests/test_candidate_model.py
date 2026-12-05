"""E5 (ADR-0009): the reference model block on premium candidates. Deterministic, hermetic.

The block must (1) match the engine exactly, (2) use the seller's sign, (3) fail closed per part,
and (4) never change the premium score or eligibility.
"""
import copy
import math
import random
import unittest
from unittest.mock import patch

from hedge_desk import premium_score as PS
from hedge_desk.options import bsm, bsm_pde
from hedge_desk.options import candidate_model as CM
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


def gbm_closes(n, seed=4, sigma=0.18):
    rng = random.Random(seed)
    closes = [500.0]
    for _ in range(n):
        closes.append(closes[-1] * math.exp(rng.gauss(-0.5 * sigma ** 2 / 252,
                                                      sigma / math.sqrt(252))))
    return closes


def strip_model(out):
    out = copy.deepcopy(out)
    for key in ("income_structures", "gated_income_structures", "premium_universe"):
        for row in out.get(key) or []:
            row.pop("model", None)
    return out


class ReviewRound1(unittest.TestCase):
    """E5 independent review: each test kills a mutant that survived before."""

    def chain(self):
        rows = []
        for strike, iv, credit in ((450, 0.18, "0.95"), (460, 0.17, "1.40"), (440, 0.19, "0.60"),
                                   (470, 0.16, "1.90")):
            rows.append({"contract_id": f"SPY270108P00{strike}000--SPY270108P00{strike - 5}000",
                         "days_to_expiration": 35, "net_credit": credit,
                         "maximum_loss": str(5 - float(credit)), "short_leg_iv": iv})
        return {"symbol": "SPY", "underlying_bid": "499.9", "underlying_ask": "500.1",
                "income_structures": rows}

    def test_order_and_ranking_identical_without_the_block(self):
        with_block = PS.rank_chain_income(self.chain(), 0.12, R, None, 0.17)
        with patch.object(PS, "_model_block", lambda *a, **k: {}):
            without = PS.rank_chain_income(self.chain(), 0.12, R, None, 0.17)
        self.assertEqual(strip_model(with_block), strip_model(without))
        ids = [r["contract_id"] for r in with_block["income_structures"]]
        self.assertEqual(len(set(ids)), 4)
        self.assertNotEqual(ids, [r["contract_id"] for r in self.chain()["income_structures"]],
                            "fixture must be reordered by the ranking, or order is not tested")

    def test_two_legs_never_share_a_cached_result(self):
        out = PS.rank_chain_income(self.chain(), 0.12, R, None, 0.17)
        q = PS.DEFAULT_DIVIDEND_YIELD["SPY"]
        for row in out["income_structures"]:
            strike = PS.parse_occ(row["contract_id"].split("--")[0])["strike"]
            iv = row["short_leg_iv"]
            ref = bsm_pde.assignment_risk(500.0, strike, 35 / 365, R, iv, q,
                                          n_space=CM.ASSIGNMENT_GRID[0], n_time=CM.ASSIGNMENT_GRID[1])
            self.assertEqual(row["model"]["assignment"]["exercise_boundary_today"],
                             CM._sig3(ref["exercise_boundary_today"]), strike)
            self.assertIsNotNone(row["model"]["assignment"]["spot_above_boundary_pct"])

    def test_dividend_yield_reaches_the_block(self):
        a = model_reference(SPOT, K, False, DTE, IV, R, 0.0)["greeks"]["delta_shares"]
        b = model_reference(SPOT, K, False, DTE, IV, R, 0.03)["greeks"]["delta_shares"]
        self.assertNotEqual(a, b)
        out = PS.rank_chain_income(self.chain(), 0.12, R, 0.03, 0.17)
        row = out["income_structures"][0]
        strike = PS.parse_occ(row["contract_id"].split("--")[0])["strike"]
        g = bsm.greeks(500.0, strike, 35 / 365, R, row["short_leg_iv"], "put", 0.03)
        self.assertAlmostEqual(row["model"]["greeks"]["delta_shares"], round(-g.delta * 100, 2))

    def test_closes_flow_through_ranking_and_rescore_keeps_the_verdict(self):
        closes = gbm_closes(1000)
        out = PS.rank_chain_income(self.chain(), 0.12, R, None, 0.17, closes)
        mr = out["income_structures"][0]["model"]["model_risk"]
        self.assertEqual(mr["reason"], "OK")
        self.assertEqual(mr["returns_available"], 1000)
        again = PS.rank_chain_income(out, 0.12, R, None, 0.17)            # no closes: re-score
        self.assertEqual(again["income_structures"][0]["model"]["model_risk"], mr)

    def test_in_the_money_put_is_not_a_tail(self):
        mr = model_reference(SPOT, 520.0, False, DTE, IV, R, Q, closes=gbm_closes(1000))["model_risk"]
        self.assertEqual(mr["reason"], "STRIKE_NOT_IN_TAIL")

    def test_iv_ratios_values_and_labels(self):
        ivr = model_reference(SPOT, K, False, DTE, 0.20, R, Q, realized_vol_annual=0.16,
                              atm_iv_benchmark=0.15)["iv_vs_realized"]
        self.assertEqual(ivr["short_leg_iv_over_rv"], 1.25)
        self.assertEqual(ivr["atm_iv_over_rv"], round(0.15 / 0.16, 3))
        self.assertIn("score uses", ivr["atm_label"])

    def test_model_risk_labels_caveat_and_ratio_only_with_a_difference(self):
        mr = model_reference(SPOT, K, False, DTE, IV, R, Q, closes=gbm_closes(1000))["model_risk"]
        self.assertEqual(mr["probability_basis"], "REFERENCE_ONLY_DELAYED_DATA")
        self.assertIn("does not separate", mr["caveat"])
        self.assertTrue(mr["plain"])
        self.assertIn("model_probability_at_realized_vol", mr)
        if mr["verdict"] == "CONSISTENT":
            self.assertIsNone(mr["ratio"])
        short = model_reference(SPOT, K, False, DTE, IV, R, Q, closes=gbm_closes(400))["model_risk"]
        self.assertEqual(short["reason"], "INSUFFICIENT_HISTORY")
        self.assertEqual(short["returns_required"], CM.required_returns(24))
        self.assertIn(str(CM.required_returns(24)), short["note"])
        self.assertIn("caveat", short)

    def test_extreme_inputs_never_raise(self):
        for args in ((SPOT, K, False, 3650, 50.0), (SPOT, SPOT, False, 1e-6, 1e-12),
                     (SPOT, K, True, 3650, 50.0)):
            m = model_reference(*args, R, Q)
            self.assertEqual(m["basis"], "REFERENCE_ONLY_DELAYED_DATA")

    def test_any_block_error_becomes_model_error_not_a_crash(self):
        def boom(*a, **k):
            raise ZeroDivisionError
        with patch.object(PS, "_model_block", boom):
            out = PS.rank_chain_income(self.chain(), 0.12, R, None, 0.17)
        m = out["income_structures"][0]["model"]
        self.assertEqual((m["reason"], m["trade_authorized"], m["affects_score"]),
                         ("MODEL_ERROR", False, False))

    def test_unparseable_leg_is_still_reference_only(self):
        m = PS._model_block({"contract_id": "garbage"}, 500.0, 0.12, R, 0.0, None)
        self.assertEqual((m["basis"], m["trade_authorized"], m["affects_score"]),
                         ("REFERENCE_ONLY_DELAYED_DATA", False, False))


class ReviewRound2(unittest.TestCase):
    """E5 review round 2 nits: pin the order, the model probability and fresh closes."""

    chain = ReviewRound1.chain

    def test_rows_are_in_rank_key_order(self):
        rows = PS.rank_chain_income(self.chain(), 0.12, R, None, 0.17)["income_structures"]
        self.assertEqual(rows, sorted(rows, key=PS.rank_key))
        ids = [r["contract_id"] for r in rows]
        self.assertNotEqual(ids, sorted(ids), "fixture must separate rank order from id order")

    def test_model_probability_is_the_engine_value(self):
        closes = gbm_closes(1000)
        mr = model_reference(SPOT, K, False, DTE, IV, R, Q, closes=closes)["model_risk"]
        tc = CM.model_risk.tail_check(CM.model_risk.log_returns(closes), "down", K / SPOT,
                                      mr["horizon_trading_days"], R, Q)
        self.assertEqual(mr["model_probability_at_realized_vol"], tc.model_at_realized)
        self.assertEqual(mr["history_frequency"], tc.empirical)

    def test_new_closes_replace_the_prior_verdict(self):
        first = PS.rank_chain_income(self.chain(), 0.12, R, None, 0.17, gbm_closes(1000))
        new = gbm_closes(1200, seed=9, sigma=0.35)
        again = PS.rank_chain_income(first, 0.12, R, None, 0.17, new)
        fresh = PS.rank_chain_income(self.chain(), 0.12, R, None, 0.17, new)
        got = {r["contract_id"]: r["model"]["model_risk"] for r in again["income_structures"]}
        want = {r["contract_id"]: r["model"]["model_risk"] for r in fresh["income_structures"]}
        self.assertEqual(got, want)
        self.assertEqual(next(iter(got.values()))["returns_available"], 1200)


if __name__ == "__main__":
    unittest.main()
