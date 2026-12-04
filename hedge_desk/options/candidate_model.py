"""Reference model block for a premium candidate's short leg (ADR-0009, item E5).

Attaches, next to (never inside) the premium score, what the Black-Scholes engine says about the
short option the desk would sell:

* **Greeks** for one short contract (x100, seller's sign): theta per day in USD (positive = the
  seller collects decay), delta in shares, gamma in shares per $1, vega per vol point in USD.
* **IV versus realized volatility**, two labelled ratios: the short leg's own (skewed) IV over
  realized, and the ATM benchmark (VIX for SPY) over realized, which is the one the score uses.
* **Assignment risk** for a short put: the American early-exercise boundary today, how far spot
  is above it, and the early-exercise premium (``bsm_pde.assignment_risk``).
* **Model-risk check** (``model_risk``): history versus a constant-volatility model at the strike,
  with its caveat, when at least 250 daily returns are available; otherwise it says so.

Every block is ``REFERENCE_ONLY_DELAYED_DATA`` (ADR-0008 C3). It does not change the score, the
eligibility, any gate or the Risk of Ruin, and it never authorizes a trade. Each sub-block fails
closed with a reason code. Option time uses calendar days / 365 (the IV convention); the history
check uses trading days (dte x 252 / 365).
"""
from __future__ import annotations

import math
from functools import lru_cache
from typing import Optional, Sequence

from hedge_desk.options import bsm, bsm_pde, model_risk

BASIS = "REFERENCE_ONLY_DELAYED_DATA"
MULTIPLIER = 100
# 0.05-0.07 s per solve. Against an 800x800 grid over 216 wheel cases (review, E5): boundary
# error up to ~0.17% of spot at IV <= 0.25 and ~0.33% at IV 0.6; premium error <= 4.5e-4/share.
# Displayed values are rounded to match (boundary 3 significant figures, distance 1 decimal).
ASSIGNMENT_GRID = (200, 100)
CAVEAT = ("Compares history with a constant-volatility model at the history's average volatility. "
          "A difference can come from volatility that changes over time or from fat tails; this "
          "check does not separate them. Reference only, delayed data.")
_ERRORS = (ValueError, RuntimeError, ArithmeticError)


def _num(x) -> bool:
    return isinstance(x, (int, float)) and not isinstance(x, bool) and math.isfinite(x)


def _greeks_block(spot, strike, is_call, t, iv, rate, q) -> dict:
    g = bsm.greeks(spot, strike, t, rate, iv, "call" if is_call else "put", q)
    # Seller's sign: a short contract has the opposite exposure of the long option.
    return {
        "reason": "OK",
        "option_value": round(g.price, 4),
        "theta_per_day_usd": round(-g.theta_per_day * MULTIPLIER, 2),
        "delta_shares": round(-g.delta * MULTIPLIER, 2),
        "gamma_shares_per_dollar": round(-g.gamma * MULTIPLIER, 4),
        "vega_per_vol_point_usd": round(-g.vega_per_vol_point * MULTIPLIER, 2),
        "pde_residual": bsm.pde_residual(g, spot, rate, iv, q),
        "model": f"{bsm.MODEL_ID} {bsm.MODEL_VERSION}",
        "convention": "one short contract (x100), seller's sign; theta per calendar day",
    }


def _sig3(x: float) -> float:
    return round(x, 2 - int(math.floor(math.log10(abs(x))))) if x else 0.0


@lru_cache(maxsize=1024)
def _assignment_cached(spot, strike, t, iv, rate, q) -> tuple:
    a = bsm_pde.assignment_risk(spot, strike, t, rate, iv, q,
                                n_space=ASSIGNMENT_GRID[0], n_time=ASSIGNMENT_GRID[1])
    return (a["exercise_boundary_today"], a["spot_above_boundary_pct"],
            a["early_exercise_premium"], a["model"])


def _assignment_block(spot, strike, t, iv, rate, q) -> dict:
    boundary, pct, premium, model = _assignment_cached(spot, strike, t, iv, rate, q)
    return {
        "reason": "OK" if boundary is not None else "NO_EXERCISE_REGION",
        "exercise_boundary_today": None if boundary is None else _sig3(boundary),
        "spot_above_boundary_pct": None if pct is None else round(pct, 1),
        "early_exercise_premium": round(premium, 4),
        "model": model,
        "grid": list(ASSIGNMENT_GRID),
        "note": "A rational holder exercises below this price; it is not a forecast of assignment.",
    }


def required_returns(horizon: int) -> int:
    """Daily returns needed for a verdict at this horizon (30 x h windows, and MIN_RETURNS)."""
    return max(model_risk.MIN_RETURNS, 30 * horizon + horizon - 1)


def _model_risk_block(closes, strike, spot, is_call, dte_days, rate, q) -> dict:
    horizon = max(1, round(dte_days * 252 / 365))
    need = required_returns(horizon)
    base = {"probability_basis": BASIS, "caveat": CAVEAT, "horizon_trading_days": horizon,
            "returns_required": need, "returns_available": max(len(closes or ()) - 1, 0),
            "model": f"{model_risk.MODEL_ID} {model_risk.MODEL_VERSION}"}
    m = strike / spot
    side = "up" if is_call else "down"
    if (side == "down") != (m < 1):
        return dict(base, reason="STRIKE_NOT_IN_TAIL", note="Strike is on the other side of spot.")
    if base["returns_available"] < need:
        return dict(base, reason="INSUFFICIENT_HISTORY",
                    note=(f"Needs at least {need} daily returns for a {horizon}-trading-day "
                          f"horizon; {base['returns_available']} available."))
    tc = model_risk.tail_check(model_risk.log_returns(closes), side, m, horizon, rate, q)
    if tc.verdict == "INSUFFICIENT_HISTORY":
        return dict(base, reason="INSUFFICIENT_HISTORY", note=tc.plain)
    return dict(base, reason="OK", verdict=tc.verdict, plain=tc.plain,
                history_frequency=tc.empirical,
                model_probability_at_realized_vol=tc.model_at_realized,
                # A ratio is shown only with a verdict that a difference exists (and its caveat).
                ratio=(tc.ratio_at_realized if tc.verdict in ("UNDERSTATES", "OVERSTATES")
                       else None))


def model_reference(spot: float, strike: float, is_call: bool, dte_days: float,
                    iv: Optional[float], rate: float = 0.0, q: float = 0.0,
                    realized_vol_annual: Optional[float] = None,
                    closes: Optional[Sequence[float]] = None,
                    atm_iv_benchmark: Optional[float] = None) -> dict:
    """The reference model block for one short leg. Each part fails closed with a reason."""
    out: dict = {"basis": BASIS, "trade_authorized": False,
                 "affects_score": False}
    if not (_num(spot) and _num(strike) and _num(dte_days) and spot > 0 and strike > 0
            and dte_days > 0 and _num(rate) and _num(q)):
        out["reason"] = "INVALID_INPUT"
        return out
    out["reason"] = "OK"
    t = dte_days / 365.0
    if not (_num(iv) and iv > 0):
        out["greeks"] = {"reason": "IV_UNAVAILABLE"}
        out["assignment"] = {"reason": "IV_UNAVAILABLE"}
    else:
        try:
            out["greeks"] = _greeks_block(spot, strike, is_call, t, iv, rate, q)
        except _ERRORS as exc:
            out["greeks"] = {"reason": "MODEL_REFUSED", "note": str(exc)}
        if is_call:
            out["assignment"] = {"reason": "NOT_APPLICABLE_CALL",
                                 "note": "Early assignment on a short call is driven by dividends; "
                                         "not modelled here."}
        else:
            try:
                out["assignment"] = _assignment_block(spot, strike, t, iv, rate, q)
            except _ERRORS as exc:
                out["assignment"] = {"reason": "MODEL_REFUSED", "note": str(exc)}
    rv_ok = _num(realized_vol_annual) and realized_vol_annual > 0
    if rv_ok and _num(iv) and iv > 0:
        ivr = {"reason": "OK", "realized_vol_annual": round(realized_vol_annual, 4),
               "short_leg_iv": round(iv, 4),
               "short_leg_iv_over_rv": round(iv / realized_vol_annual, 3),
               "short_leg_label": "short-leg IV / realized (includes skew)"}
        if _num(atm_iv_benchmark) and atm_iv_benchmark > 0:
            ivr.update({"atm_iv": round(atm_iv_benchmark, 4),
                        "atm_iv_over_rv": round(atm_iv_benchmark / realized_vol_annual, 3),
                        "atm_label": "ATM (VIX) / realized, the ratio the score uses"})
        out["iv_vs_realized"] = ivr
    else:
        out["iv_vs_realized"] = {"reason": "IV_OR_RV_UNAVAILABLE"}
    try:
        out["model_risk"] = _model_risk_block(closes, strike, spot, is_call, dte_days, rate, q)
    except _ERRORS as exc:
        out["model_risk"] = {"reason": "MODEL_REFUSED", "note": str(exc),
                             "probability_basis": BASIS, "caveat": CAVEAT}
    return out


__all__ = ["BASIS", "CAVEAT", "model_reference", "required_returns"]
