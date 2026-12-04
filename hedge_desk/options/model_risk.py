"""Model-risk check: the Black-Scholes tail versus the tail the price history shows (ADR-0009, E4).

Black-Scholes assumes lognormal prices. Real returns have fat tails and volatility clustering
(Voigt, *The Statistical Mechanics of Financial Markets*), and models fail exactly where their
assumptions fail (Weatherall, *The Physics of Finance*). For each strike this module compares:

* the probability the model gives to finishing beyond the strike over the horizon, and
* the frequency with which the real history moved that far over the same horizon,

and reports the ratio, a Wilson interval on the empirical frequency, and the sample's daily
excess kurtosis, in plain words.

Two model probabilities are shown, because they answer different questions:

* ``at_realized`` (the verdict): constant-volatility Black-Scholes at the history's average
  (realized) volatility. The history's own drift is removed first and replaced with the model's
  drift r - q - sigma^2/2, so a stock that simply went up a lot is not read as a fat tail
  (review, E4). A ratio above 1 means moves this large happened more often than a constant-vol
  lognormal model predicts. That can come from **volatility that changes over time** or from
  **fat tails**; this check does not separate the two, and it says so.
* ``at_iv``: Black-Scholes at the strike's own implied vol, shown for reference only. It mixes the
  variance risk premium, today's volatility and drift, so it is never worded as "understates".

The interval: overlapping windows are not independent, and volatility clusters, so the
effective sample size comes from a Newey-West (Bartlett) long-run variance of the 0/1 hit series
with lag max(h, 20), capped at n / h (with few, rare hits Newey-West underestimates the
long-run variance of overlapping windows, and the cap keeps the 21-day interval honest: review,
E4). When volatility clusters strongly, the 1-day interval is narrower than its stated 95% (it
missed about 20% of the time in a GARCH(1,1) simulation); the verdict there is still fair,
because the unconditional tail really is heavier. The estimation error in realized volatility
itself is not carried into the interval. At long horizons the check has little power: "no clear difference" is not proof of
a thin tail. Horizons are trading days, t = h / 252 (option IVs quoted on a 365-day year differ
by about 1% at 30 days).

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


RATIO_DISPLAY_CAP = 100.0
MODEL_FLOOR = 1e-6           # below this the model gives the move essentially zero probability


def _num(x) -> bool:
    return isinstance(x, (int, float)) and not isinstance(x, bool) and math.isfinite(x)


def log_returns(closes: Sequence[float]) -> List[float]:
    """Daily log returns from closes in date order. Fails closed on a non-positive close."""
    if any(not _num(c) or c <= 0 for c in closes):
        raise ValueError("closes must be finite positive numbers")
    return [math.log(b / a) for a, b in zip(closes, closes[1:])]


def _upper_tail(x: float) -> float:
    """1 - N(x) without cancellation (accurate far into the tail, unlike 0.5 * (1 + erf))."""
    return 0.5 * math.erfc(x / math.sqrt(2.0))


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
    if n < 2:
        raise ValueError("need at least 2 returns")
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
    model_at_realized: Optional[float]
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
    excess_kurtosis: Optional[float]   # of DAILY log returns
    realized_vol: Optional[float]
    tails: Tuple[TailCheck, ...]
    basis: str = BASIS
    model_id: str = MODEL_ID
    model_version: str = MODEL_VERSION


def _model_prob(side: str, moneyness: float, t: float, r: float, q: float, sigma: float) -> float:
    """Black-Scholes (risk-neutral) probability that S_T is beyond K = moneyness * S."""
    _, d2 = bsm._d1_d2(1.0, moneyness, t, r, sigma, q)
    return _upper_tail(d2) if side == "down" else _upper_tail(-d2)


def _n_effective(hits: Sequence[int], horizon_days: int) -> float:
    """Effective sample size for the mean of a dependent 0/1 series (Newey-West, Bartlett)."""
    n = len(hits)
    p = sum(hits) / n
    if p in (0.0, 1.0):
        return n / horizon_days                    # no variance to estimate; overlap-only bound
    dev = [h - p for h in hits]
    gamma0 = sum(d * d for d in dev) / n
    lag = min(max(horizon_days, 20), n - 1)
    lrv = gamma0
    for k in range(1, lag + 1):
        gk = sum(dev[i] * dev[i + k] for i in range(n - k)) / n
        lrv += 2 * (1 - k / (lag + 1)) * gk
    if lrv <= 0:
        return n / horizon_days
    return min(n / horizon_days, n * gamma0 / lrv)


def recentred(daily: Sequence[float], r: float, q: float, rv: float) -> List[float]:
    """Daily returns with the history's mean replaced by the model's drift (r - q - rv^2/2)/252."""
    mean = sum(daily) / len(daily)
    model_drift = (r - q - 0.5 * rv * rv) / TRADING_DAYS
    return [x - mean + model_drift for x in daily]


def _verdict(emp: float, lo: float, hi: float, model: float) -> str:
    if lo > model:
        return "UNDERSTATES"
    if hi < model:
        return "OVERSTATES"
    return "CONSISTENT"


def tail_check(daily: Sequence[float], side: str, moneyness: float, horizon_days: int,
               r: float = 0.0, q: float = 0.0, iv: Optional[float] = None) -> TailCheck:
    """One strike: model tail probability versus empirical frequency over ``horizon_days``."""
    if side not in ("down", "up"):
        raise ValueError("side must be 'down' or 'up'")
    if not (moneyness > 0 and math.isfinite(moneyness)) or horizon_days < 1:
        raise ValueError("bad moneyness or horizon")
    if (side == "down") != (moneyness < 1):
        raise ValueError("a down tail needs moneyness < 1, an up tail > 1")
    if not (_num(r) and _num(q)):
        raise ValueError("r and q must be finite numbers")
    if any(not _num(x) for x in daily):
        raise ValueError("returns must be finite numbers")
    t = horizon_days / TRADING_DAYS
    n_win = len(daily) - horizon_days + 1
    if len(daily) < MIN_RETURNS or n_win < 30 * horizon_days:
        return TailCheck(side, moneyness, horizon_days, None, None, None, None, None,
                         None, None, "INSUFFICIENT_HISTORY", "Not enough history to judge this tail.",
                         max(n_win, 0), max(n_win, 0) / horizon_days)
    rv = realized_vol(daily)
    m_rv = _model_prob(side, moneyness, t, r, q, rv)
    m_iv = _model_prob(side, moneyness, t, r, q, iv) if (_num(iv) and iv > 0) else None
    # Remove the history's own drift and use the model's (review, E4): otherwise a strong past
    # trend reads as a fat tail on one side and hides it on the other.
    cum = [0.0]
    for x in recentred(daily, r, q, rv):
        cum.append(cum[-1] + x)
    windows = [cum[i + horizon_days] - cum[i] for i in range(n_win)]
    cut = math.log(moneyness)
    hit_series = [1 if (w <= cut if side == "down" else w >= cut) else 0 for w in windows]
    hits = sum(hit_series)
    emp = hits / n_win
    n_eff = _n_effective(hit_series, horizon_days)
    lo, hi = wilson(emp * n_eff, n_eff)
    verdict = _verdict(emp, lo, hi, m_rv)
    ratio_rv = emp / m_rv if m_rv >= MODEL_FLOOR else None
    ratio_iv = emp / m_iv if m_iv is not None and m_iv >= MODEL_FLOOR else None
    days = "trading day" if horizon_days == 1 else "trading days"
    move = f"{abs(moneyness - 1) * 100:.0f}% {'drop' if side == 'down' else 'rise'}"
    span = f"a {move} in {horizon_days} {days}"
    caveat = ("This can come from volatility that changes over time or from fat tails; "
              "this check does not separate them.")
    if verdict == "UNDERSTATES" and ratio_rv is None:
        plain = (f"Over this history, {span} happened {hits} {'time' if hits == 1 else 'times'} in {n_win} windows; a "
                 f"constant-volatility Black-Scholes model gives it essentially zero probability. "
                 + caveat)
    elif verdict == "UNDERSTATES":
        shown = (f">x{RATIO_DISPLAY_CAP:.0f}" if ratio_rv > RATIO_DISPLAY_CAP
                 else f"x{ratio_rv:.1f}")
        plain = (f"Over this history, {span} happened {shown} as often as a constant-volatility "
                 f"Black-Scholes model at the history's average volatility predicts (history "
                 f"{emp:.2%}, model {m_rv:.2%}). " + caveat)
    elif verdict == "OVERSTATES":
        plain = (f"Over this history, {span} happened less often than a constant-volatility "
                 f"Black-Scholes model predicts (history {emp:.2%}, model {m_rv:.2%}).")
    else:
        plain = (f"History shows no clear difference from the model for {span} (history "
                 f"{emp:.2%}, 95% {lo:.2%}-{hi:.2%}; model {m_rv:.2%}). Absence of evidence is "
                 f"not proof of a thin tail.")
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
           "log_returns", "model_risk", "realized_vol", "recentred", "tail_check", "wilson"]
