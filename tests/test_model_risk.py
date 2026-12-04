"""E4 (ADR-0009): model-risk check, Black-Scholes tail versus the empirical tail.

Deterministic and hermetic. Fixtures are seeded simulations with a known answer (synthetic data
is for test fixtures only, SOUL rule 1): lognormal returns must read CONSISTENT, fat-tailed
Student-t returns at the same variance must read UNDERSTATES. Real price history is read at run
time from the desk's EOD feed and is never committed (redistribution_allowed is False).
"""
import math
import random
import unittest

from hedge_desk.options import bsm
from hedge_desk.options import model_risk as M

SIGMA = 0.20
DT = 1 / 252


def closes_from(returns, start=100.0):
    out = [start]
    for x in returns:
        out.append(out[-1] * math.exp(x))
    return out


def lognormal_returns(n, seed=7):
    rng = random.Random(seed)
    mu = -0.5 * SIGMA * SIGMA * DT            # risk-neutral drift with r = q = 0
    return [rng.gauss(mu, SIGMA * math.sqrt(DT)) for _ in range(n)]


def student_t_returns(n, df=3, seed=11):
    """Student-t daily returns scaled to the same variance as the lognormal case."""
    rng = random.Random(seed)
    scale = SIGMA * math.sqrt(DT) / math.sqrt(df / (df - 2))
    out = []
    for _ in range(n):
        z = rng.gauss(0, 1)
        chi2 = sum(rng.gauss(0, 1) ** 2 for _ in range(df))
        out.append(scale * z / math.sqrt(chi2 / df))
    return out


class Statistics(unittest.TestCase):
    def test_wilson_reference_value(self):
        # 10 of 100: the Wilson 95% interval is 0.0552 to 0.1744 (Agresti & Coull 1998, Table 1 form).
        lo, hi = M.wilson(10, 100)
        self.assertAlmostEqual(lo, 0.0552, places=4)
        self.assertAlmostEqual(hi, 0.1744, places=4)

    def test_excess_kurtosis_by_hand(self):
        xs = [1.0, 2.0, 3.0, 4.0, 10.0]
        n = len(xs)
        m = sum(xs) / n
        m2 = sum((x - m) ** 2 for x in xs) / n
        m4 = sum((x - m) ** 4 for x in xs) / n
        g2 = m4 / m2 ** 2 - 3
        expected = ((n + 1) * g2 + 6) * (n - 1) / ((n - 2) * (n - 3))
        self.assertAlmostEqual(M.excess_kurtosis(xs), expected, places=12)

    def test_kurtosis_normal_near_zero_and_student_t_fat(self):
        self.assertLess(abs(M.excess_kurtosis(lognormal_returns(20000))), 0.15)
        self.assertGreater(M.excess_kurtosis(student_t_returns(20000)), 2.0)

    def test_realized_vol_recovers_sigma(self):
        self.assertAlmostEqual(M.realized_vol(lognormal_returns(20000)), SIGMA, delta=0.005)

    def test_model_probability_is_black_scholes(self):
        # P(S_T < K) = N(-d2): check against the closed form's d2 directly.
        t, k = 30 / 252, 0.9
        d2 = (math.log(1 / k) + (0.03 - 0.5 * 0.25 ** 2) * t) / (0.25 * math.sqrt(t))
        self.assertAlmostEqual(M._model_prob("down", k, t, 0.03, 0.0, 0.25),
                               bsm._ncdf(-d2), places=14)


class TailVerdicts(unittest.TestCase):
    def test_lognormal_history_is_consistent_with_the_model(self):
        daily = lognormal_returns(20000)
        for side, m in (("down", 0.95), ("down", 0.90), ("up", 1.05)):
            tc = M.tail_check(daily, side, m, 21)
            self.assertEqual(tc.verdict, "CONSISTENT", tc.plain)
            self.assertLessEqual(tc.empirical_low, tc.model_at_realized)
            self.assertGreaterEqual(tc.empirical_high, tc.model_at_realized)

    def test_fat_tails_are_flagged_as_understated(self):
        daily = student_t_returns(20000)
        tc = M.tail_check(daily, "down", 0.96, 1)          # about a 3-sd daily drop
        self.assertEqual(tc.verdict, "UNDERSTATES", tc.plain)
        self.assertGreater(tc.ratio_at_realized, 1.5)
        self.assertIn("understates", tc.plain)
        self.assertIn("x", tc.plain)

    def test_effective_sample_size_accounts_for_overlap(self):
        daily = lognormal_returns(1000)
        tc = M.tail_check(daily, "down", 0.95, 20)
        self.assertEqual(tc.n_windows, 1000 - 20 + 1)
        self.assertAlmostEqual(tc.n_effective, tc.n_windows / 20)

    def test_iv_ratio_reported_alongside(self):
        daily = lognormal_returns(5000)
        tc = M.tail_check(daily, "down", 0.9, 21, iv=0.30)
        self.assertIsNotNone(tc.model_at_iv)
        self.assertGreater(tc.model_at_iv, tc.model_at_realized)   # higher vol, fatter model tail
        self.assertAlmostEqual(tc.ratio_at_iv, tc.empirical / tc.model_at_iv)


class Report(unittest.TestCase):
    def test_report_is_reference_only_and_complete(self):
        closes = closes_from(lognormal_returns(2000))
        rep = M.model_risk(closes, [("down", 0.9, 0.22), ("up", 1.1, None)], 21,
                           as_of="2026-12-03")
        self.assertEqual(rep.reason, "OK")
        self.assertEqual(rep.basis, "REFERENCE_ONLY_DELAYED_DATA")
        self.assertEqual(rep.n_returns, 2000)
        self.assertEqual(len(rep.tails), 2)
        self.assertEqual(rep.as_of, "2026-12-03")

    def test_short_history_fails_closed(self):
        rep = M.model_risk(closes_from(lognormal_returns(100)), [("down", 0.9, None)], 21)
        self.assertEqual(rep.reason, "INSUFFICIENT_HISTORY")
        self.assertEqual(rep.tails, ())
        self.assertIsNone(rep.excess_kurtosis)
        tc = M.tail_check(lognormal_returns(300), "down", 0.9, 21)   # n_eff = 13.3 < 30
        self.assertEqual(tc.verdict, "INSUFFICIENT_HISTORY")
        self.assertIsNone(tc.empirical)

    def test_bad_inputs_raise(self):
        with self.assertRaises(ValueError):
            M.log_returns([100, 0, 101])
        with self.assertRaises(ValueError):
            M.log_returns([100, float("nan"), 101])
        daily = lognormal_returns(500)
        for args in (("sideways", 0.9, 21), ("down", 1.1, 21), ("up", 0.9, 21), ("down", 0.9, 0)):
            with self.assertRaises(ValueError):
                M.tail_check(daily, *args)


if __name__ == "__main__":
    unittest.main()
