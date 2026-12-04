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


def drifting_normal_returns(n, annual_log_drift, seed):
    rng = random.Random(seed)
    return [rng.gauss(annual_log_drift * DT, SIGMA * math.sqrt(DT)) for _ in range(n)]


def garch_returns(n, seed, omega_ann=0.04 * 0.02, alpha=0.08, beta=0.90):
    """GARCH(1,1) with NORMAL shocks: clustered volatility, no fat tail given today's vol."""
    rng = random.Random(seed)
    omega = omega_ann * DT
    var = omega / (1 - alpha - beta)
    out = []
    for _ in range(n):
        x = math.sqrt(var) * rng.gauss(0, 1)
        out.append(x)
        var = omega + alpha * x * x + beta * var
    return out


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

    def test_realized_vol_exact_reference(self):
        # returns 0.01, -0.01, 0.02, 0.00: mean 0.005, sum of squares 0.00050, n - 1 = 3.
        self.assertAlmostEqual(M.realized_vol([0.01, -0.01, 0.02, 0.0]),
                               math.sqrt(0.0005 / 3 * 252), places=12)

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
        self.assertIn("as often as a constant-volatility", tc.plain)
        self.assertIn("does not separate them", tc.plain)          # honest about the cause

    def test_effective_sample_size_accounts_for_overlap(self):
        daily = lognormal_returns(2000)
        tc = M.tail_check(daily, "down", 0.95, 20)
        self.assertEqual(tc.n_windows, 2000 - 20 + 1)
        # Overlapping 20-day windows carry roughly n/20 independent observations, not n.
        self.assertLess(tc.n_effective, tc.n_windows / 5)
        self.assertGreater(tc.n_effective, tc.n_windows / 80)

    def test_false_alarm_rate_near_nominal(self):
        """Review E4: 400 seeded runs, not 40. Nominal two-sided rate is 5%."""
        flags = sum(M.tail_check(lognormal_returns(1000, seed=s), "down", 0.96, 1).verdict
                    != "CONSISTENT" for s in range(1000, 1400))
        self.assertLessEqual(flags / 400, 0.08)

    def test_a_strong_past_drift_is_not_read_as_a_fat_tail(self):
        """Review E4: +25%/yr of drift with normal returns used to read UNDERSTATES ~70%."""
        flags = sum(M.tail_check(drifting_normal_returns(2520, 0.25, s), "up", 1.10, 21).verdict
                    == "UNDERSTATES" for s in range(60))
        self.assertLessEqual(flags, 4)

    def test_deep_21_day_put_strike_false_alarms_bounded(self):
        """Review E4 round 2: uncapped Newey-West flagged 16% at 0.85 / 21 days."""
        flags = sum(M.tail_check(lognormal_returns(2520, seed=s), "down", 0.85, 21).verdict
                    != "CONSISTENT" for s in range(3000, 3100))
        self.assertLessEqual(flags, 8)

    def test_recentring_uses_the_model_drift_exactly(self):
        daily = lognormal_returns(1000)
        r, q, h = 0.05, 0.01, 21
        rv = M.realized_vol(daily)
        rc = M.recentred(daily, r, q, rv)
        windows = [sum(rc[i:i + h]) for i in range(len(rc) - h + 1)]
        # Daily mean is exact; the window mean equals h times it up to edge effects, so check daily.
        self.assertAlmostEqual(sum(rc) / len(rc), (r - q - 0.5 * rv * rv) / 252, places=14)
        self.assertAlmostEqual(sum(windows) / len(windows), h * (r - q - 0.5 * rv * rv) / 252,
                               delta=2e-3)

    def test_volatility_clustering_is_named_as_a_possible_cause(self):
        tc = M.tail_check(garch_returns(5000, seed=3), "down", 0.96, 1)
        self.assertEqual(tc.verdict, "UNDERSTATES")      # GARCH, normal shocks: clustering only
        self.assertIn("volatility that changes over time", tc.plain)

    def test_a_crash_the_model_calls_impossible_does_not_crash(self):
        """Review E4 blocker: two -30% days at 15% vol raised TypeError."""
        rng = random.Random(5)
        daily = [rng.gauss(0, 0.15 * math.sqrt(DT)) for _ in range(1000)]
        daily[300] = daily[700] = math.log(0.70)
        tc = M.tail_check(daily, "down", 0.75, 1)
        self.assertEqual(tc.verdict, "UNDERSTATES")
        self.assertIsNone(tc.ratio_at_realized)
        self.assertIn("essentially zero probability", tc.plain)
        self.assertIn("2 times", tc.plain)
        self.assertGreater(tc.model_at_realized, 0.0)               # erfc, not 0.5*(1+erf)
        rep = M.model_risk([100 * math.exp(sum(daily[:i])) for i in range(1001)],
                           [("down", 0.75, None)], 1)
        self.assertEqual(rep.reason, "OK")

    def test_huge_ratio_is_capped_in_the_text(self):
        rng = random.Random(9)
        daily = [rng.gauss(0, 0.15 * math.sqrt(DT)) for _ in range(1000)]
        for i in (100, 400, 800):
            daily[i] = math.log(0.94)
        tc = M.tail_check(daily, "down", 0.96, 1)       # model ~1e-5, history 3 in 1000
        self.assertIsNotNone(tc.ratio_at_realized)
        self.assertGreater(tc.ratio_at_realized, 100)
        self.assertIn(">x100", tc.plain)
        self.assertIn("1 trading day ", tc.plain)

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
        self.assertIsNone(tc.model_at_realized)                     # JSON-safe, not NaN
        tc = M.tail_check(lognormal_returns(100), "down", 0.96, 1)   # below MIN_RETURNS
        self.assertEqual(tc.verdict, "INSUFFICIENT_HISTORY")
        for short in ([], [0.01]):                                    # no ZeroDivisionError
            self.assertEqual(M.tail_check(short, "down", 0.9, 1).verdict, "INSUFFICIENT_HISTORY")

    def test_bad_iv_gives_no_iv_probability(self):
        daily = lognormal_returns(1000)
        for iv in (0, -0.2, float("nan"), True):
            tc = M.tail_check(daily, "down", 0.9, 21, iv=iv)
            self.assertIsNone(tc.model_at_iv, iv)
            self.assertIsNone(tc.ratio_at_iv, iv)

    def test_bad_inputs_raise(self):
        with self.assertRaises(ValueError):
            M.log_returns([100, 0, 101])
        with self.assertRaises(ValueError):
            M.log_returns([100, float("nan"), 101])
        with self.assertRaises(ValueError):
            M.log_returns([True, 2, 3])
        daily = lognormal_returns(500)
        for args in (("sideways", 0.9, 21), ("down", 1.1, 21), ("up", 0.9, 21), ("down", 0.9, 0)):
            with self.assertRaises(ValueError):
                M.tail_check(daily, *args)


if __name__ == "__main__":
    unittest.main()
