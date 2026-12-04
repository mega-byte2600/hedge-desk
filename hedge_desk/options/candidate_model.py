"""Reference model block for a premium candidate's short leg (ADR-0009, item E5).

Attaches, next to (never inside) the premium score, what the Black-Scholes engine says about the
short option the desk would sell:

* **Greeks** for one short contract (x100, seller's sign): theta per day in USD (positive = the
  seller collects decay), delta in shares, gamma in shares per $1, vega per vol point in USD.
* **IV versus realized volatility** (the vol edge the score already uses, shown as a ratio).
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
from typing import Dict, Optional, Sequence, Tuple

from hedge_desk.options import bsm, bsm_pde, model_risk

BASIS = "REFERENCE_ONLY_DELAYED_DATA"
MULTIPLIER = 100
ASSIGNMENT_GRID = (200, 100)      # 0.05 s per solve; boundary within ~0.1 of a 400x400 grid
_ASSIGN_CACHE: Dict[Tuple, dict] = {}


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


def _assignment_block(spot, strike, t, iv, rate, q) -> dict:
    key = (round(spot, 2), round(strike, 2), round(t, 6), round(iv, 4), round(rate, 5), round(q, 5))
    if key not in _ASSIGN_CACHE:
        a = bsm_pde.assignment_risk(spot, strike, t, rate, iv, q,
                                    n_space=ASSIGNMENT_GRID[0], n_time=ASSIGNMENT_GRID[1])
        boundary = a["exercise_boundary_today"]
        _ASSIGN_CACHE[key] = {
            "reason": "OK" if boundary is not None else "NO_EXERCISE_REGION",
            "exercise_boundary_today": None if boundary is None else round(boundary, 2),
            "spot_above_boundary_pct": (None if a["spot_above_boundary_pct"] is None
                                        else round(a["spot_above_boundary_pct"], 2)),
            "early_exercise_premium": round(a["early_exercise_premium"], 4),
            "model": a["model"],
            "note": ("A rational holder exercises below this price; it is not a forecast of "
                     "assignment."),
        }
    return dict(_ASSIGN_CACHE[key])


def _model_risk_block(closes, strike, spot, is_call, dte_days, rate, q) -> dict:
    if not closes or len(closes) < model_risk.MIN_RETURNS + 1:
        return {"reason": "INSUFFICIENT_HISTORY",
                "note": (f"Needs at least {model_risk.MIN_RETURNS} daily returns; "
                         f"{max(len(closes or ()) - 1, 0)} available.")}
    m = strike / spot
    side = "up" if is_call else "down"
    if (side == "down") != (m < 1):
        return {"reason": "STRIKE_NOT_IN_TAIL", "note": "Strike is on the other side of spot."}
    horizon = max(1, round(dte_days * 252 / 365))
    tc = model_risk.tail_check(model_risk.log_returns(closes), side, m, horizon, rate, q)
    return {"reason": "OK" if tc.verdict != "INSUFFICIENT_HISTORY" else "INSUFFICIENT_HISTORY",
            "verdict": tc.verdict, "plain": tc.plain,
            "history_frequency": tc.empirical, "model_probability": tc.model_at_realized,
            "ratio": tc.ratio_at_realized, "horizon_trading_days": horizon,
            "model": f"{model_risk.MODEL_ID} {model_risk.MODEL_VERSION}"}


def model_reference(spot: float, strike: float, is_call: bool, dte_days: float,
                    iv: Optional[float], rate: float = 0.0, q: float = 0.0,
                    realized_vol_annual: Optional[float] = None,
                    closes: Optional[Sequence[float]] = None) -> dict:
    """The reference model block for one short leg. Never raises; each part fails closed."""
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
        except ValueError as exc:
            out["greeks"] = {"reason": "MODEL_REFUSED", "note": str(exc)}
        if is_call:
            out["assignment"] = {"reason": "NOT_APPLICABLE_CALL",
                                 "note": "Early assignment on a short call is driven by dividends; "
                                         "not modelled here."}
        else:
            try:
                out["assignment"] = _assignment_block(spot, strike, t, iv, rate, q)
            except (ValueError, RuntimeError) as exc:
                out["assignment"] = {"reason": "MODEL_REFUSED", "note": str(exc)}
    if _num(iv) and iv > 0 and _num(realized_vol_annual) and realized_vol_annual > 0:
        out["iv_vs_realized"] = {"reason": "OK", "iv": round(iv, 4),
                                 "realized_vol_annual": round(realized_vol_annual, 4),
                                 "ratio": round(iv / realized_vol_annual, 3)}
    else:
        out["iv_vs_realized"] = {"reason": "IV_OR_RV_UNAVAILABLE"}
    try:
        out["model_risk"] = _model_risk_block(closes, strike, spot, is_call, dte_days, rate, q)
    except ValueError as exc:
        out["model_risk"] = {"reason": "MODEL_REFUSED", "note": str(exc)}
    return out


__all__ = ["BASIS", "model_reference"]
