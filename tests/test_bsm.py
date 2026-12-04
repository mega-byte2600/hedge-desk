"""E1 (ADR-0009): closed-form Black-Scholes-Merton engine, verified against exact references.

Deterministic and hermetic. References are cited by example number only (Hull, *Options,
Futures, and Other Derivatives*); values are compared at the precision the text prints.
The PDE itself is the strongest test: Theta + (r-q)S*Delta + 1/2 sigma^2 S^2 Gamma - rV = 0.
"""
import math
import unittest

from hedge_desk.options import bsm


class HullReferenceCases(unittest.TestCase):
    def test_example_15_6_call_and_put_prices(self):
        # S=42, K=40, r=10%, sigma=20%, T=0.5 -> call 4.76, put 0.81
        c = bsm.price(42, 40, 0.5, 0.10, 0.20, "call")
        p = bsm.price(42, 40, 0.5, 0.10, 0.20, "put")
        self.assertAlmostEqual(c, 4.76, places=2)
        self.assertAlmostEqual(p, 0.81, places=2)

    def test_chapter_19_greeks_example(self):
        # S=49, K=50, r=5%, sigma=20%, T=20/52: call 2.40, delta 0.522, gamma 0.066,
        # theta -4.31 per year, vega 12.1 (per 1.00 of vol), rho 8.91 (per 1.00 of rate)
        g = bsm.greeks(49, 50, 20 / 52, 0.05, 0.20, "call")
        self.assertAlmostEqual(g.price, 2.40, places=2)
        self.assertAlmostEqual(g.delta, 0.522, places=3)
        self.assertAlmostEqual(g.gamma, 0.066, places=3)
        self.assertAlmostEqual(g.theta, -4.31, places=2)
        self.assertAlmostEqual(g.vega, 12.1, places=1)
        self.assertAlmostEqual(g.rho, 8.91, places=2)
        self.assertAlmostEqual(g.theta_per_day, -4.31 / 365, places=4)


class Identities(unittest.TestCase):
    CASES = [(100, 90, 45 / 365, 0.045, 0.18, 0.013), (100, 100, 0.25, 0.05, 0.30, 0.0),
             (512.3, 470, 33 / 365, 0.043, 0.16, 0.012), (20, 25, 2.0, 0.01, 0.65, 0.02)]

    def test_put_call_parity_with_dividend_yield(self):
        for s, k, t, r, v, q in self.CASES:
            c = bsm.price(s, k, t, r, v, "call", q)
            p = bsm.price(s, k, t, r, v, "put", q)
            self.assertAlmostEqual(c - p, s * math.exp(-q * t) - k * math.exp(-r * t), places=10)

    def test_greeks_match_finite_differences(self):
        h = 1e-4
        for s, k, t, r, v, q in self.CASES:
            for kind in ("call", "put"):
                g = bsm.greeks(s, k, t, r, v, kind, q)
                f = lambda S=s, T=t, R=r, V=v, K=k, KD=kind, Q=q: bsm.price(S, K, T, R, V, KD, Q)  # noqa: E731
                d = (f(S=s + h) - f(S=s - h)) / (2 * h)
                gam = (f(S=s + h) - 2 * f() + f(S=s - h)) / (h * h)
                vega = (f(V=v + h) - f(V=v - h)) / (2 * h)
                rho = (f(R=r + h) - f(R=r - h)) / (2 * h)
                theta = -(f(T=t + h) - f(T=t - h)) / (2 * h)       # dV/dt = -dV/dT
                self.assertAlmostEqual(g.delta, d, places=6)
                self.assertAlmostEqual(g.gamma, gam, delta=1e-4 * max(1, abs(gam)))
                self.assertAlmostEqual(g.vega, vega, places=5)
                self.assertAlmostEqual(g.rho, rho, places=5)
                self.assertAlmostEqual(g.theta, theta, places=4)

    def test_the_equation_holds_on_a_grid(self):
        """The Black-Scholes PDE, used as a test: residual ~ 0 everywhere on a grid."""
        worst = 0.0
        for kind in ("call", "put"):
            for s in (50, 80, 95, 100, 105, 120, 200):
                for t in (5 / 365, 30 / 365, 0.25, 1.0, 3.0):
                    for q in (0.0, 0.02):
                        g = bsm.greeks(s, 100, t, 0.045, 0.25, kind, q)
                        worst = max(worst, abs(bsm.pde_residual(g, s, 0.045, 0.25, q)))
        self.assertLess(worst, 1e-9)


class ImpliedVolatility(unittest.TestCase):
    def test_roundtrip_calls_and_puts(self):
        for kind in ("call", "put"):
            for vol in (0.05, 0.12, 0.25, 0.6, 1.5):
                for k in (70, 95, 100, 110, 140):
                    t = 40 / 365
                    px = bsm.price(100, k, t, 0.04, vol, kind, 0.01)
                    fwd = 100 * math.exp(-0.01 * t) - k * math.exp(-0.04 * t)
                    intrinsic = max(fwd, 0.0) if kind == "call" else max(-fwd, 0.0)
                    res = bsm.implied_vol(px, 100, k, t, 0.04, kind, 0.01)
                    if px - intrinsic < 1e-6:
                        # Little or no time value: the solver may refuse, but must NEVER return
                        # a wrong vol labelled OK (review finding, E1).
                        if res.reason == "OK":
                            self.assertAlmostEqual(res.value, vol, places=4, msg=(kind, vol, k))
                        else:
                            self.assertIsNone(res.value)
                        continue
                    self.assertEqual(res.reason, "OK", (kind, vol, k, px))
                    self.assertAlmostEqual(res.value, vol, places=5)

    def test_regression_tiny_time_value_is_not_a_false_ok(self):
        """Review E1: a deep OTM put with ~4e-11 of value used to return 0.3 'OK'."""
        t = 7 / 365
        px = bsm.price(100, 70, t, 0.04, 0.40, "put", 0.01)
        res = bsm.implied_vol(px, 100, 70, t, 0.04, "put", 0.01)
        if res.reason == "OK":
            self.assertAlmostEqual(res.value, 0.40, places=4)
        else:
            self.assertIsNone(res.value)

    def test_nan_and_unsolvable_return_no_number(self):
        self.assertEqual(bsm.implied_vol(float("nan"), 100, 100, 0.5, 0.03, "call").reason,
                         "INVALID_INPUT")
        px = bsm.price(100, 100, 0.5, 0.03, 12.0, "call")          # true vol beyond bracket
        res = bsm.implied_vol(px, 100, 100, 0.5, 0.03, "call")
        self.assertIsNone(res.value)
        self.assertNotEqual(res.reason, "OK")

    def test_prices_outside_no_arbitrage_bounds_fail_closed(self):
        self.assertEqual(bsm.implied_vol(150.0, 100, 100, 0.5, 0.03, "call").reason,
                         "ABOVE_UPPER_BOUND")
        self.assertEqual(bsm.implied_vol(0.0001, 100, 50, 0.5, 0.03, "call").reason,
                         "BELOW_INTRINSIC")
        self.assertIsNone(bsm.implied_vol(-1, 100, 100, 0.5, 0.03, "put").value)


class FailClosed(unittest.TestCase):
    def test_invalid_inputs_raise(self):
        for bad in ((0, 100, 0.5, 0.03, 0.2), (100, -1, 0.5, 0.03, 0.2),
                    (100, 100, 0.5, 0.03, 0.0), (100, 100, -0.1, 0.03, 0.2),
                    (float("nan"), 100, 0.5, 0.03, 0.2)):
            with self.assertRaises(ValueError):
                bsm.price(*bad, "put")
        with self.assertRaises(ValueError):
            bsm.price(100, 100, 0.5, 0.03, 0.2, "straddle")
        with self.assertRaises(ValueError):                         # bools are not numbers
            bsm.price(True, True, 0.5, 0.03, 0.2, "call")
        with self.assertRaises(ValueError):                         # sigma*sqrt(t) underflow
            bsm.price(100, 100, 1e-300, 0.03, 1e-300, "call")

    def test_at_expiry_is_intrinsic(self):
        self.assertEqual(bsm.price(90, 100, 0.0, 0.03, 0.2, "put"), 10.0)
        self.assertEqual(bsm.price(90, 100, 0.0, 0.03, 0.2, "call"), 0.0)


if __name__ == "__main__":
    unittest.main()
