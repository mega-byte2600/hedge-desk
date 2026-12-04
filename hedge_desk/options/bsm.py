"""Black-Scholes-Merton engine, closed form (ADR-0009, item E1). Model ``bsm-pde-1.0.0``.

Solves the PDE the GP cited (Black & Scholes 1973, *JPE* 81(3):637-654), with a continuous
dividend yield q (Merton):

    dV/dt + (r - q) S dV/dS + 1/2 sigma^2 S^2 d2V/dS2 - r V = 0

Greeks follow the textbook convention: theta = dV/dt in calendar time (per year; negative for
long options), vega per 1.00 of volatility, rho per 1.00 of rate. ``pde_residual`` plugs the
Greeks back into the equation, so the engine checks itself.

Deterministic and stdlib-only. Research use only: the outputs are model values, not prices to
trade. Probabilities on delayed data stay reference-only (ADR-0008 C3). This module never
computes, estimates or substitutes the authoritative Risk of Ruin value.
"""
from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Optional

MODEL_ID = "bsm-pde"
MODEL_VERSION = "1.0.0"
_KINDS = ("call", "put")


def _ncdf(x: float) -> float:
    return 0.5 * (1.0 + math.erf(x / math.sqrt(2.0)))


def _npdf(x: float) -> float:
    return math.exp(-0.5 * x * x) / math.sqrt(2.0 * math.pi)


def _check(s: float, k: float, t: float, r: float, sigma: float, kind: str, q: float) -> None:
    vals = (s, k, t, r, sigma, q)
    if any(not isinstance(v, (int, float)) or math.isnan(v) or math.isinf(v) for v in vals):
        raise ValueError("inputs must be finite numbers")
    if s <= 0 or k <= 0:
        raise ValueError("spot and strike must be positive")
    if t < 0:
        raise ValueError("time to expiry must be >= 0")
    if sigma <= 0:
        raise ValueError("volatility must be > 0")
    if kind not in _KINDS:
        raise ValueError("kind must be 'call' or 'put'")


def _d1_d2(s: float, k: float, t: float, r: float, sigma: float, q: float):
    vt = sigma * math.sqrt(t)
    d1 = (math.log(s / k) + (r - q + 0.5 * sigma * sigma) * t) / vt
    return d1, d1 - vt


def price(s: float, k: float, t: float, r: float, sigma: float, kind: str,
          q: float = 0.0) -> float:
    """European option value. At t = 0 returns intrinsic value."""
    _check(s, k, t, r, sigma, kind, q)
    if t == 0:
        return max(s - k, 0.0) if kind == "call" else max(k - s, 0.0)
    d1, d2 = _d1_d2(s, k, t, r, sigma, q)
    df, dq = math.exp(-r * t), math.exp(-q * t)
    if kind == "call":
        return s * dq * _ncdf(d1) - k * df * _ncdf(d2)
    return k * df * _ncdf(-d2) - s * dq * _ncdf(-d1)


@dataclass(frozen=True)
class Greeks:
    kind: str
    price: float
    delta: float
    gamma: float
    theta: float        # dV/dt per year (calendar time)
    vega: float         # per 1.00 of volatility
    rho: float          # per 1.00 of rate
    model_id: str = MODEL_ID
    model_version: str = MODEL_VERSION

    @property
    def theta_per_day(self) -> float:
        return self.theta / 365.0

    @property
    def vega_per_vol_point(self) -> float:
        return self.vega / 100.0


def greeks(s: float, k: float, t: float, r: float, sigma: float, kind: str,
           q: float = 0.0) -> Greeks:
    """Price and all first-order Greeks plus gamma. Requires t > 0."""
    _check(s, k, t, r, sigma, kind, q)
    if t == 0:
        raise ValueError("Greeks need time to expiry > 0")
    d1, d2 = _d1_d2(s, k, t, r, sigma, q)
    df, dq, rt = math.exp(-r * t), math.exp(-q * t), math.sqrt(t)
    gamma = dq * _npdf(d1) / (s * sigma * rt)
    vega = s * dq * _npdf(d1) * rt
    decay = -s * dq * _npdf(d1) * sigma / (2 * rt)
    if kind == "call":
        delta = dq * _ncdf(d1)
        theta = decay - r * k * df * _ncdf(d2) + q * s * dq * _ncdf(d1)
        rho = k * t * df * _ncdf(d2)
    else:
        delta = dq * (_ncdf(d1) - 1.0)
        theta = decay + r * k * df * _ncdf(-d2) - q * s * dq * _ncdf(-d1)
        rho = -k * t * df * _ncdf(-d2)
    return Greeks(kind, price(s, k, t, r, sigma, kind, q), delta, gamma, theta, vega, rho)


def pde_residual(g: Greeks, s: float, r: float, sigma: float, q: float = 0.0) -> float:
    """theta + (r - q) S delta + 1/2 sigma^2 S^2 gamma - r V. Zero when the model is right."""
    return g.theta + (r - q) * s * g.delta + 0.5 * sigma * sigma * s * s * g.gamma - r * g.price


@dataclass(frozen=True)
class ImpliedVol:
    value: Optional[float]
    reason: str           # OK | BELOW_INTRINSIC | ABOVE_UPPER_BOUND | INVALID_INPUT | NO_CONVERGENCE
    iterations: int = 0


def implied_vol(option_price: float, s: float, k: float, t: float, r: float, kind: str,
                q: float = 0.0, tol: float = 1e-10, max_iter: int = 200) -> ImpliedVol:
    """Implied volatility by safeguarded Newton (vega) inside a shrinking bisection bracket.

    Fails closed with a reason code when the price is outside the no-arbitrage band.
    """
    try:
        _check(s, k, max(t, 1e-12), r, 0.2, kind, q)
    except ValueError:
        return ImpliedVol(None, "INVALID_INPUT")
    if not isinstance(option_price, (int, float)) or option_price <= 0 or t <= 0:
        return ImpliedVol(None, "INVALID_INPUT")
    df, dq = math.exp(-r * t), math.exp(-q * t)
    lower = max(s * dq - k * df, 0.0) if kind == "call" else max(k * df - s * dq, 0.0)
    upper = s * dq if kind == "call" else k * df
    if option_price <= lower:
        return ImpliedVol(None, "BELOW_INTRINSIC")
    if option_price >= upper:
        return ImpliedVol(None, "ABOVE_UPPER_BOUND")
    lo, hi, v = 1e-6, 10.0, 0.3
    for i in range(1, max_iter + 1):
        diff = price(s, k, t, r, v, kind, q) - option_price
        if abs(diff) < tol:
            return ImpliedVol(v, "OK", i)
        if diff > 0:
            hi = v
        else:
            lo = v
        vega = greeks(s, k, t, r, v, kind, q).vega
        step = v - diff / vega if vega > 1e-12 else None
        v = step if step is not None and lo < step < hi else 0.5 * (lo + hi)
    return ImpliedVol(v, "NO_CONVERGENCE", max_iter)


__all__ = ["MODEL_ID", "MODEL_VERSION", "Greeks", "ImpliedVol", "greeks", "implied_vol",
           "pde_residual", "price"]
