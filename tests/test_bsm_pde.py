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
         (100, 110, 0.25, 0.03, 0.35, "call", 0.02),
         (100, 100, 20.0, 0.05, 0.80, "call", 0.0)]      # long-dated, high vol (review, E2)

# r=5%, sigma=20%, T=1, K=100: the American put exercise boundary at tau=T, found by an
# independent bisection on a 20,000-step tree (review, E3). Within one grid step.
S_STAR_T1 = 81.05


def crr_american(s, k, t, r, sigma, q=0.0, steps=2000, kind="put"):
    """Independent reference: Cox-Ross-Rubinstein binomial American option."""
    dt = t / steps
    u = math.exp(sigma * math.sqrt(dt))
    d = 1 / u
    p = (math.exp((r - q) * dt) - d) / (u - d)
    disc = math.exp(-r * dt)
    sign = 1.0 if kind == "call" else -1.0
    vals = [max(sign * (s * u ** j * d ** (steps - j) - k), 0.0) for j in range(steps + 1)]
    for n in range(steps - 1, -1, -1):
        vals = [max(disc * (p * vals[j + 1] + (1 - p) * vals[j]),
                    sign * (s * u ** j * d ** (n - j) - k)) for j in range(n + 1)]
    return vals[0]


def tree_reference(s, k, t, r, sigma, q=0.0, kind="put"):
    """Average of N and N+1 steps: cancels most of CRR's odd/even oscillation."""
    return 0.5 * (crr_american(s, k, t, r, sigma, q, 2000, kind)
                  + crr_american(s, k, t, r, sigma, q, 2001, kind))


class EuropeanMatchesClosedForm(unittest.TestCase):
    def test_price_and_greeks_at_grid_400(self):
        for s, k, t, r, v, kind, q in CASES:
            res = P.solve(s, k, t, r, v, kind, q, n_space=400, n_time=400)
            g = bsm.greeks(s, k, t, r, v, kind, q)
            self.assertAlmostEqual(res.price, g.price, delta=1e-3, msg=(s, k, kind))
            self.assertAlmostEqual(res.delta, g.delta, delta=2e-3, msg=(s, k, kind))
            self.assertAlmostEqual(res.gamma, g.gamma, delta=5e-3 * max(g.gamma, 1e-3) + 1e-4)
            self.assertAlmostEqual(res.theta, g.theta, delta=2e-3 * abs(g.theta) + 2e-3)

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

    def test_theta_is_second_order_in_time(self):
        """BDF2 over the last two steps (review, E2). A first-order difference misses by ~1%."""
        for t in (7 / 365, 30 / 365):
            exact = bsm.greeks(100, 100, t, 0.05, 0.2, "put").theta
            res = P.solve(100, 100, t, 0.05, 0.2, "put", n_space=400, n_time=40)
            self.assertLess(abs(res.theta - exact) / abs(exact), 1e-3, msg=t)

    def test_rannacher_startup_damps_the_payoff_kink(self):
        """Without the implicit start-up steps, CN rings at the strike and gamma is garbage."""
        args = (100, 100, 1 / 52, 0.05, 0.2, "put")
        exact = bsm.greeks(*args).gamma
        with_r = P.solve(*args, n_space=400, n_time=20, rannacher=4).gamma
        without = P.solve(*args, n_space=400, n_time=20, rannacher=0).gamma
        self.assertLess(abs(with_r - exact) / exact, 1e-2)
        self.assertGreater(abs(without - exact) / exact, 1.0)


class AmericanPut(unittest.TestCase):
    def test_matches_independent_binomial_tree(self):
        for s, k, t, r, v, q in [(100, 100, 1.0, 0.05, 0.20, 0.0), (50, 50, 5 / 12, 0.10, 0.40, 0.0),
                                 (512, 470, 33 / 365, 0.043, 0.16, 0.012), (90, 100, 0.5, 0.06, 0.3, 0.0)]:
            pde = P.solve(s, k, t, r, v, "put", q, american=True, n_space=400, n_time=400).price
            tree = tree_reference(s, k, t, r, v, q)
            self.assertAlmostEqual(pde, tree, delta=3e-3, msg=(s, k, t))

    def test_american_at_least_european_and_intrinsic(self):
        for s in (70, 85, 100, 115):
            res = P.solve(s, 100, 0.75, 0.05, 0.25, "put", american=True, n_space=200, n_time=200)
            self.assertGreaterEqual(res.price, res.european_price - 1e-9)
            self.assertGreaterEqual(res.price, max(100 - s, 0.0) - 1e-9)
            self.assertGreaterEqual(res.early_exercise_premium, -1e-9)

    def test_exercise_boundary_is_finite_monotone_and_correct(self):
        """Review E3: the old test passed with a wrong or NaN boundary. This one cannot."""
        n = 300
        res = P.solve(100, 100, 1.0, 0.05, 0.2, "put", american=True, n_space=n, n_time=n)
        stars = [b[1] for b in res.boundary]
        self.assertEqual(len(stars), n + 3)                      # 4 Rannacher + (n - 1) CN steps
        self.assertTrue(all(math.isfinite(st) for st in stars))
        self.assertTrue(all(st < 100 for st in stars))
        # One grid step in S at the boundary: S* (e^dx - 1), dx = 2 * half-width / n.
        step = S_STAR_T1 * (math.exp(2 * 6.0 * 0.2 / n) - 1)
        # Longer time to expiry -> lower boundary, step by step (up to interpolation jitter).
        for a, b in zip(stars, stars[1:]):
            self.assertLessEqual(b, a + 0.25 * step)
        # The end of the curve (tau = T, i.e. today) is the reported boundary, and it is right.
        self.assertAlmostEqual(stars[-1], S_STAR_T1, delta=0.25 * step)
        self.assertLess(stars[-1], stars[0])                     # not the near-expiry end

    def test_american_call_without_dividend_equals_european(self):
        res = P.solve(100, 100, 0.5, 0.05, 0.25, "call", american=True, n_space=300, n_time=300)
        euro = bsm.price(100, 100, 0.5, 0.05, 0.25, "call")
        self.assertAlmostEqual(res.price, euro, delta=3e-3)
        self.assertLess(res.early_exercise_premium, 3e-3)

    def test_long_dated_american_call_without_dividend_has_no_premium(self):
        """Re-review E3: the direct call grid let the S - K floor bind (premium 0.086)."""
        res = P.solve(100, 100, 20.0, 0.04, 0.8, "call", american=True, n_space=300, n_time=300)
        euro = bsm.price(100, 100, 20.0, 0.04, 0.8, "call")
        self.assertLess(res.early_exercise_premium, 1e-3)
        self.assertAlmostEqual(res.european_price, euro, delta=1e-3)
        self.assertAlmostEqual(res.price, euro, delta=1e-3)

    def test_american_call_greeks_and_boundary_by_symmetry(self):
        args = (100, 100, 1.0, 0.03, 0.25)
        q, h = 0.08, 0.5
        res = P.solve(*args, "call", q, american=True, n_space=400, n_time=400)
        up = P.solve(100 + h, *args[1:], "call", q, american=True, n_space=400, n_time=400).price
        dn = P.solve(100 - h, *args[1:], "call", q, american=True, n_space=400, n_time=400).price
        self.assertAlmostEqual(res.delta, (up - dn) / (2 * h), delta=2e-3)
        self.assertAlmostEqual(res.gamma, (up - 2 * res.price + dn) / (h * h), delta=2e-3)
        stars = [b[1] for b in res.boundary]
        self.assertTrue(all(math.isfinite(x) and x > 100 for x in stars))   # call: above strike
        self.assertGreaterEqual(stars[-1], stars[0])            # rises with time to expiry

    def test_rannacher_argument_is_validated(self):
        for bad in (True, 1.5, -1, 17):
            with self.assertRaises(ValueError):
                P.solve(100, 100, 0.5, 0.05, 0.2, "put", rannacher=bad)

    def test_american_call_with_dividend_matches_tree(self):
        args = (100, 100, 1.0, 0.03, 0.25, 0.08)
        res = P.solve(*args[:5], "call", args[5], american=True, n_space=400, n_time=400)
        tree = tree_reference(*args, kind="call")
        self.assertAlmostEqual(res.price, tree, delta=3e-3)
        self.assertGreater(res.early_exercise_premium, 0.05)

    def test_zero_rate_no_dividend_put_has_no_early_exercise_value(self):
        res = P.solve(100, 100, 0.5, 0.0, 0.25, "put", american=True, n_space=200, n_time=200)
        self.assertAlmostEqual(res.early_exercise_premium, 0.0, delta=2e-3)

    def test_assignment_risk_view_is_reference_only(self):
        a = P.assignment_risk(100, 100, 1.0, 0.05, 0.2)
        self.assertEqual(a["basis"], "REFERENCE_ONLY_DELAYED_DATA")
        self.assertGreater(a["early_exercise_premium"], 0.3)
        step = S_STAR_T1 * (math.exp(2 * 6.0 * 0.2 / 300) - 1)
        self.assertAlmostEqual(a["exercise_boundary_today"], S_STAR_T1, delta=0.25 * step)
        self.assertAlmostEqual(a["spot_above_boundary_pct"], (100 / S_STAR_T1 - 1) * 100,
                               delta=0.6)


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
