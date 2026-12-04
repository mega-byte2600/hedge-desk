"""Model-risk check: the Black-Scholes tail versus the tail the price history shows (ADR-0009, E4).

Black-Scholes assumes lognormal prices. Real returns have fat tails and volatility clustering
(Voigt, *The Statistical Mechanics of Financial Markets*), and models fail exactly where their
assumptions fail (Weatherall, *The Physics of Finance*). For each strike this module compares:

* the probability the model gives to finishing beyond the strike over the horizon, and
* the frequency with which the real history moved that far over the same horizon,

and reports the ratio, a Wilson interval on the empirical frequency, and the sample's excess
kurtosis, in plain words ("the model understates this tail by x2.3").

Two model probabilities are shown, because they answer different questions:

* ``at_iv``: Black-Scholes at the strike's own implied vol. This is risk-neutral, so it includes
  the variance risk premium; it is what the option's price implies.
* ``at_realized``: Black-Scholes at the history's own realized vol. The vol level is matched, so
  the ratio isolates the **shape** of the tail (fat tails), which is the model risk.

Overlapping horizon windows are used for the frequency (unbiased), but the interval uses the
effective sample size n / horizon, because overlapping windows are not independent.

Reference-only research output on delayed data (ADR-0008 C3). It never feeds a gate, never
authorizes a trade and never computes, estimates or substitutes the Risk of Ruin value.
"""
from __future__ import annotations

import math
from dataclasses import dataclass
from typing import List, Optional, Sequence, Tuple

from hedge_desk.options import bsm

MODEL_ID = "bsm-model-risk"
MODEL_VERSION = "1.0.0"
TRADING_DAYS = 252
MIN_RETURNS = 250          # about one year of daily closes
BASIS = "REFERENCE_ONLY_DELAYED_DATA"
Z95 = 1.959963984540054


def log_returns(closes: Sequence[float]) -> List[float]:
    """Daily log returns from closes in date order. Fails closed on a non-positive close."""
    out = []
    for a, b in zip(closes, closes[1:]):
        if not (isinstance(a, (int, float)) and isinstance(b, (int, float))) or a <= 0 or b <= 0 \
                or not (math.isfinite(a) and math.isfinite(b)):
            raise ValueError("closes must be finite and positive")
        out.append(math.log(b / a))
    return out


def excess_kurtosis(xs: Sequence[float]) -> float:
    """Sample excess kurtosis G2 (the bias-adjusted estimator; 0 for a normal distribution)."""
    n = len(xs)
    if n < 4:
        raise ValueError("need at least 4 observations")
    m = sum(xs) / n
    m2 = sum((x - m) ** 2 for x in xs) / n
    m4 = sum((x - m) ** 4 for x in xs) / n
    if m2 == 0:
        raise ValueError("zero variance")
    g2 = m4 / (m2 * m2) - 3.0
    return ((n + 1) * g2 + 6) * (n - 1) / ((n - 2) * (n - 3))


def realized_vol(daily: Sequence[float]) -> float:
    """Annualized sample standard deviation of daily log returns."""
    n = len(daily)
    m = sum(daily) / n
    return math.sqrt(sum((x - m) ** 2 for x in daily) / (n - 1) * TRADING_DAYS)


def wilson(k: float, n: float, z: float = Z95) -> Tuple[float, float]:
    """Wilson score interval for a proportion k / n (n may be an effective, non-integer size)."""
    if n <= 0:
        raise ValueError("n must be positive")
    p = k / n
    den = 1 + z * z / n
    centre = (p + z * z / (2 * n)) / den
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return max(0.0, centre - half), min(1.0, centre + half)


@dataclass(frozen=True)
class TailCheck:
    side: str                       # "down" (put strike) or "up" (call strike)
    moneyness: float                # strike / spot
    horizon_days: int               # trading days
    empirical: Optional[float]      # frequency of moves at least this far
    empirical_low: Optional[float]
    empirical_high: Optional[float]
    model_at_iv: Optional[float]
    model_at_realized: float
    ratio_at_iv: Optional[float]    # empirical / model
    ratio_at_realized: Optional[float]
    verdict: str                    # UNDERSTATES | CONSISTENT | OVERSTATES | INSUFFICIENT_HISTORY
    plain: str
    n_windows: int
    n_effective: float


@dataclass(frozen=True)
class ModelRiskReport:
    reason: str                     # OK | INSUFFICIENT_HISTORY
    as_of: Optional[str]
    n_returns: int
    excess_kurtosis: Optional[float]
    realized_vol: Optional[float]
    tails: Tuple[TailCheck, ...]
    basis: str = BASIS
    model_id: str = MODEL_ID
    model_version: str = MODEL_VERSION


def _model_prob(side: str, moneyness: float, t: float, r: float, q: float, sigma: float) -> float:
    """Black-Scholes (risk-neutral) probability that S_T is beyond K = moneyness * S."""
    _, d2 = bsm._d1_d2(1.0, moneyness, t, r, sigma, q)
    return bsm._ncdf(-d2) if side == "down" else bsm._ncdf(d2)


def _verdict(emp: float, lo: float, hi: float, model: float) -> Tuple[str, Optional[float]]:
    ratio = emp / model if model > 0 else None
    if lo > model:
        return "UNDERSTATES", ratio
    if hi < model:
        return "OVERSTATES", ratio
    return "CONSISTENT", ratio


def tail_check(daily: Sequence[float], side: str, moneyness: float, horizon_days: int,
               r: float = 0.0, q: float = 0.0, iv: Optional[float] = None) -> TailCheck:
    """One strike: model tail probability versus empirical frequency over ``horizon_days``."""
    if side not in ("down", "up"):
        raise ValueError("side must be 'down' or 'up'")
    if not (moneyness > 0 and math.isfinite(moneyness)) or horizon_days < 1:
        raise ValueError("bad moneyness or horizon")
    if (side == "down") != (moneyness < 1):
        raise ValueError("a down tail needs moneyness < 1, an up tail > 1")
    t = horizon_days / TRADING_DAYS
    rv = realized_vol(daily)
    m_rv = _model_prob(side, moneyness, t, r, q, rv)
    m_iv = _model_prob(side, moneyness, t, r, q, iv) if iv is not None else None
    # Overlapping h-day log returns.
    cum = [0.0]
    for x in daily:
        cum.append(cum[-1] + x)
    windows = [cum[i + horizon_days] - cum[i] for i in range(len(daily) - horizon_days + 1)]
    n_win = len(windows)
    n_eff = n_win / horizon_days
    if len(daily) < MIN_RETURNS or n_eff < 30:
        return TailCheck(side, moneyness, horizon_days, None, None, None, m_iv, m_rv, None, None,
                         "INSUFFICIENT_HISTORY", "Not enough history to judge this tail.",
                         n_win, n_eff)
    cut = math.log(moneyness)
    hits = sum(1 for w in windows if (w <= cut if side == "down" else w >= cut))
    emp = hits / n_win
    lo, hi = wilson(emp * n_eff, n_eff)
    verdict, ratio_rv = _verdict(emp, lo, hi, m_rv)
    ratio_iv = emp / m_iv if m_iv else None
    move = f"{abs(moneyness - 1) * 100:.0f}% {'drop' if side == 'down' else 'rise'}"
    if verdict == "UNDERSTATES":
        plain = (f"At matched volatility the model understates a {move} in {horizon_days} trading "
                 f"days by x{ratio_rv:.1f} (history {emp:.2%}, model {m_rv:.2%}).")
    elif verdict == "OVERSTATES":
        plain = (f"At matched volatility the model overstates a {move} in {horizon_days} trading "
                 f"days (history {emp:.2%}, model {m_rv:.2%}).")
    else:
        plain = (f"History is consistent with the model for a {move} in {horizon_days} trading "
                 f"days (history {emp:.2%}, 95% {lo:.2%}-{hi:.2%}; model {m_rv:.2%}).")
    return TailCheck(side, moneyness, horizon_days, emp, lo, hi, m_iv, m_rv, ratio_iv, ratio_rv,
                     verdict, plain, n_win, n_eff)


def model_risk(closes: Sequence[float], strikes: Sequence[Tuple[str, float, Optional[float]]],
               horizon_days: int, r: float = 0.0, q: float = 0.0,
               as_of: Optional[str] = None) -> ModelRiskReport:
    """Full report for one underlying. ``strikes`` is (side, strike / spot, strike IV or None)."""
    daily = log_returns(closes)
    if len(daily) < MIN_RETURNS:
        return ModelRiskReport("INSUFFICIENT_HISTORY", as_of, len(daily), None, None, ())
    tails = tuple(tail_check(daily, side, m, horizon_days, r, q, iv) for side, m, iv in strikes)
    return ModelRiskReport("OK", as_of, len(daily), excess_kurtosis(daily), realized_vol(daily),
                           tails)


__all__ = ["MODEL_ID", "MODEL_VERSION", "ModelRiskReport", "TailCheck", "excess_kurtosis",
           "log_returns", "model_risk", "realized_vol", "tail_check", "wilson"]
