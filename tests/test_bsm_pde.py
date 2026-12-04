"""E2 and E3 (ADR-0009): the Black-Scholes PDE solved numerically, verified.

* E2: Crank-Nicolson European prices converge to the closed form at second order.
* E3: American put >= European, a monotone early-exercise boundary, convergence, and an
  independent cross-check against a Cox-Ross-Rubinstein binomial tree built in this test.
Deterministic and hermetic.
"""
import math
import unittest

from hedge_desk.options import bsm
from hedge_desk.options import bsm_pde as P

CASES = [(42, 40, 0.5, 0.10, 0.20, "call", 0.0), (42, 40, 0.5, 0.10, 0.20, "put", 0.0),
         (100, 100, 1.0, 0.05, 0.20, "put", 0.0), (512, 470, 33 / 365, 0.043, 0.16, "put", 0.012),
         (100, 110, 0.25, 0.03, 0.35, "call", 0.02)]


def crr_american_put(s, k, t, r, sigma, q=0.0, steps=2000):
    """Independent reference: Cox-Ross-Rubinstein binomial American put."""
    dt = t / steps
    u = math.exp(sigma * math.sqrt(dt))
    d = 1 / u
    p = (math.exp((r - q) * dt) - d) / (u - d)
    disc = math.exp(-r * dt)
    vals = [max(k - s * u ** j * d ** (steps - j), 0.0) for j in range(steps + 1)]
    for n in range(steps - 1, -1, -1):
        vals = [max(disc * (p * vals[j + 1] + (1 - p) * vals[j]),
                    k - s * u ** j * d ** (n - j)) for j in range(n + 1)]
    return vals[0]


class EuropeanMatchesClosedForm(unittest.TestCase):
    def test_price_and_greeks_at_grid_400(self):
        for s, k, t, r, v, kind, q in CASES:
            res = P.solve(s, k, t, r, v, kind, q, n_space=400, n_time=400)
            g = bsm.greeks(s, k, t, r, v, kind, q)
            self.assertAlmostEqual(res.price, g.price, delta=1e-3, msg=(s, k, kind))
            self.assertAlmostEqual(res.delta, g.delta, delta=2e-3, msg=(s, k, kind))
            self.assertAlmostEqual(res.gamma, g.gamma, delta=5e-3 * max(g.gamma, 1e-3) + 1e-4)
            self.assertAlmostEqual(res.theta, g.theta, delta=0.02 * abs(g.theta) + 0.02)

    def test_second_order_convergence(self):
        s, k, t, r, v, kind, q = 100, 100, 1.0, 0.05, 0.20, "put", 0.0
        exact = bsm.price(s, k, t, r, v, kind, q)
        errs = [abs(P.solve(s, k, t, r, v, kind, q, n_space=n, n_time=n).price - exact)
                for n in (100, 200, 400)]
        self.assertGreater(errs[0] / errs[1], 3.0)     # ~4x per doubling = 2nd order
        self.assertGreater(errs[1] / errs[2], 3.0)

    def test_european_flag_has_no_premium(self):
        res = P.solve(100, 100, 0.5, 0.05, 0.2, "put")
        self.assertEqual(res.early_exercise_premium, 0.0)
        self.assertEqual(res.boundary, ())


class AmericanPut(unittest.TestCase):
    def test_matches_independent_binomial_tree(self):
        for s, k, t, r, v, q in [(100, 100, 1.0, 0.05, 0.20, 0.0), (50, 50, 5 / 12, 0.10, 0.40, 0.0),
                                 (512, 470, 33 / 365, 0.043, 0.16, 0.012), (90, 100, 0.5, 0.06, 0.3, 0.0)]:
            pde = P.solve(s, k, t, r, v, "put", q, american=True, n_space=400, n_time=400).price
            tree = crr_american_put(s, k, t, r, v, q)
            self.assertAlmostEqual(pde, tree, delta=2e-3 * max(1.0, tree), msg=(s, k, t))

    def test_american_at_least_european_and_intrinsic(self):
        for s in (70, 85, 100, 115):
            res = P.solve(s, 100, 0.75, 0.05, 0.25, "put", american=True, n_space=200, n_time=200)
            self.assertGreaterEqual(res.price, res.european_price - 1e-9)
            self.assertGreaterEqual(res.price, max(100 - s, 0.0) - 1e-9)
            self.assertGreaterEqual(res.early_exercise_premium, -1e-9)

    def test_exercise_boundary_is_below_strike_and_falls_with_time_to_expiry(self):
        res = P.solve(100, 100, 1.0, 0.05, 0.2, "put", american=True, n_space=300, n_time=300)
        taus = [b[0] for b in res.boundary]
        stars = [b[1] for b in res.boundary]
        self.assertTrue(all(st < 100 for st in stars if not math.isnan(st)))
        # Longer time to expiry -> lower boundary (more to wait for). Allow grid-step jitter.
        early = [st for tau, st in zip(taus, stars) if tau < 0.25 and not math.isnan(st)]
        late = [st for tau, st in zip(taus, stars) if tau > 0.75 and not math.isnan(st)]
        self.assertGreater(min(early), max(late) - 1.0)

    def test_zero_rate_no_dividend_put_has_no_early_exercise_value(self):
        res = P.solve(100, 100, 0.5, 0.0, 0.25, "put", american=True, n_space=200, n_time=200)
        self.assertAlmostEqual(res.early_exercise_premium, 0.0, delta=2e-3)

    def test_assignment_risk_view_is_reference_only(self):
        a = P.assignment_risk(100, 100, 1.0, 0.05, 0.2)
        self.assertEqual(a["basis"], "REFERENCE_ONLY_DELAYED_DATA")
        self.assertGreater(a["early_exercise_premium"], 0.3)
        self.assertLess(a["exercise_boundary_today"], 100)
        self.assertGreater(a["spot_above_boundary_pct"], 0)


class FailClosed(unittest.TestCase):
    def test_bad_inputs(self):
        with self.assertRaises(ValueError):
            P.solve(100, 100, 0.0, 0.05, 0.2, "put")
        with self.assertRaises(ValueError):
            P.solve(100, 100, 0.5, 0.05, 0.2, "put", n_space=10)
        with self.assertRaises(ValueError):
            P.solve(-1, 100, 0.5, 0.05, 0.2, "put")


if __name__ == "__main__":
    unittest.main()
