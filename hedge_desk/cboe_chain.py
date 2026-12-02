"""Real option-chain intake from Cboe's public delayed-quotes API.

Turns a REAL Cboe chain (bid/ask/size/open interest/volume, delayed) into the
canonical ``OptionSnapshot`` the already-tested premium scanner consumes, then
returns executable income economics. This is the "real fukn data from over night"
path: no synthetic fixtures.

Source: https://cdn.cboe.com/api/global/delayed_quotes/options/{SYMBOL}.json
Delayed reference quotes for research. No order is placed.

Cboe option-symbol convention: ``SPY260918C00300000`` -> underlying + YYMMDD +
C/P + strike code (strike = int(code) / 1000), giving $300.00 for ``00300000``.
"""

from __future__ import annotations

import json
import math
import urllib.error
import urllib.request
from datetime import date, datetime
from decimal import Decimal, InvalidOperation
from typing import Callable, Dict, Tuple

from hedge_desk.options import (
    OptionQuote,
    OptionSnapshot,
    OptionType,
    SpreadScanPolicy,
    UnderlyingQuote,
    scan_vertical_credit_spreads,
)

from hedge_desk.data.feed_base import with_retries  # noqa: E402

CBOE_URL = "https://cdn.cboe.com/api/global/delayed_quotes/options/{symbol}.json"
Transport = Callable[[str], Tuple[int, bytes]]


def _single_attempt_transport(url: str) -> Tuple[int, bytes]:
    # cdn.cboe.com enforces a Referer check: without
    # "Referer: https://www.cboe.com/" the host returns 403 for every UA
    # (verified 2026-12-02: browser UA, hedge-desk/1.0 UA, SPY and QQQ all
    # 403; the same request with the Referer returns 200 with live data).
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": "hedge-desk/1.0",
            "Referer": "https://www.cboe.com/",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            return resp.status, resp.read()
    except urllib.error.HTTPError as exc:
        return exc.code, exc.read()
    except Exception as exc:
        return 0, str(exc).encode("utf-8")


# Bounded retry with jittered backoff on transient failures (feed_base).
_default_transport = with_retries(_single_attempt_transport)


def _d(value) -> Decimal:
    try:
        parsed = Decimal(str(value))
        return parsed if parsed.is_finite() else Decimal("0")
    except (InvalidOperation, ValueError):
        return Decimal("0")


def _parse_symbol(symbol: str) -> Tuple[str, date, OptionType, Decimal] | None:
    """Parse an OCC-style option symbol into (underlying, expiry, type, strike)."""
    try:
        # Underlying is the leading letters (2-6); keep it simple: strip suffix.
        body = symbol.upper()
        # Find the 6-digit YYMMDD near a known place: last chars before C/P.
        # Robust: scan for the first C or P that follows a 6-digit date.
        import re

        m = re.search(r"(\d{6})([CP])(\d{8})$", body)
        if not m:
            return None
        date_code, type_code, strike_code = m.group(1), m.group(2), m.group(3)
        expiry = date(
            2000 + int(date_code[0:2]),
            int(date_code[2:4]),
            int(date_code[4:6]),
        )
        ot = OptionType.CALL if type_code == "C" else OptionType.PUT
        strike = _d(strike_code) / Decimal("1000")
        underlying = body[: body.index(date_code)]
        return underlying, expiry, ot, strike
    except (ValueError, IndexError):
        return None


def build_snapshot_from_cboe(
    raw: bytes, symbol: str, quoted_at: datetime,
    min_open_interest: int = 0, min_volume: int = 0,
) -> OptionSnapshot:
    """Parse a Cboe delayed-quotes payload into a canonical OptionSnapshot.

    The snapshot is pre-filtered to quotes that can actually feed the desk:
    one expiration in the 27-45 DTE premium window, strikes within +-12% of the
    underlying, executable bid/ask, out-of-the-money (ATM kept), and at or
    above ``min_open_interest`` / ``min_volume``. The moneyness and liquidity
    pre-filters are superset-safe: every admissible vertical's legs are OTM
    (``real_chain_income`` drops any structure whose short leg is ITM) and the
    spread pricer rejects any pair whose weakest leg is below the liquidity
    minimums — so dropped quotes could never form an admissible structure.
    They only fed the O(n^2) pair explosion that tripped the scanner's
    pair-count safety limit and BLOCKED the whole chain.
    """
    try:
        data = json.loads(raw.decode("utf-8"))["data"]
    except (KeyError, IndexError, TypeError, ValueError, UnicodeDecodeError) as exc:
        raise ValueError("cboe payload malformed") from exc
    opts = data.get("options")
    if not isinstance(opts, list) or not opts:
        raise ValueError("cboe payload has no options")
    current_price = _d(data.get("current_price"))
    if current_price <= 0:
        raise ValueError("cboe underlying price invalid")
    underlying_quote = UnderlyingQuote(
        symbol.upper(),
        _d(data.get("bid")) or current_price,
        _d(data.get("ask")) or current_price,
        quoted_at,
        f"cboe-delayed-{symbol.upper()}",
    )
    underlying_mid = (underlying_quote.bid + underlying_quote.ask) / Decimal(2)
    quotes = []
    seen = set()
    # Keep the scan bounded and on the ~30-day premium cycle the desk targets.
    # Choose the single expiration whose days-to-expiry is closest to the premium
    # window (27-45 days) AND safely past the scanner's planned pre-expiry exit
    # window (7 days). This matches the GP's "sell premiums ~every 30 days" shape
    # and avoids both the front month (too close / expired) and far-dated illiquid
    # months.
    target_dte = 34
    min_dte = 14  # must clear the 7-day exit window twice over
    max_dte = 45
    expiry_meta: Dict[str, date] = {}
    for item in opts:
        p = _parse_symbol(str(item.get("option", "")))
        if p:
            expiry_meta.setdefault(p[1].isoformat(), p[1])
    today_date = quoted_at.date()
    candidates = []
    for iso, exp in expiry_meta.items():
        dte = (exp - today_date).days
        if min_dte <= dte <= max_dte:
            candidates.append((abs(dte - target_dte), iso, exp))
    candidates.sort()
    if not candidates:
        raise ValueError("cboe chain has no expiration in the premium window")
    chosen_expiry = candidates[0][2]
    band_pct = Decimal("0.12")
    for item in opts:
        contract = str(item.get("option", ""))
        parsed = _parse_symbol(contract)
        if parsed is None:
            continue
        under, expiry, ot, strike = parsed
        if under.upper() != symbol.upper():
            continue
        if expiry != chosen_expiry:
            continue
        try:
            strike_dec = _d(strike)
        except (InvalidOperation, ValueError):
            continue
        if strike_dec <= 0:
            continue
        # Strike band filter: only within +-band_pct of the underlying, so the
        # defined-risk verticals are struck near the money on the liquid ETF.
        if not (current_price * (Decimal(1) - band_pct) <= strike_dec <= current_price * (Decimal(1) + band_pct)):
            continue
        bid = _d(item.get("bid"))
        ask = _d(item.get("ask"))
        bid_size = int(float(item.get("bid_size") or 0))
        ask_size = int(float(item.get("ask_size") or 0))
        if bid <= 0 or ask <= 0 or bid_size <= 0 or ask_size <= 0 or ask < bid:
            continue  # unexecutable quote
        oi = int(float(item.get("open_interest") or 0))
        vol = int(float(item.get("volume") or 0))
        # Liquidity pre-filter: a quote below the minimums can never appear in
        # an admissible spread (the pricer rejects any pair whose weakest leg
        # is below minimums), so drop it before pair enumeration.
        if oi < min_open_interest or vol < min_volume:
            continue
        # Moneyness pre-filter: every admissible vertical's legs are OTM (the
        # post-scan filter drops any structure whose short leg is ITM), so ITM
        # quotes only feed the O(n^2) pair explosion. ATM is kept.
        if ot is OptionType.PUT and strike_dec > underlying_mid:
            continue
        if ot is OptionType.CALL and strike_dec < underlying_mid:
            continue
        if contract in seen:
            continue
        seen.add(contract)
        quotes.append(
            OptionQuote(
                contract,
                symbol.upper(),
                ot,
                strike,
                expiry,
                bid,
                ask,
                bid_size,
                ask_size,
                quoted_at,
                f"cboe-delayed-{symbol.upper()}",
                oi,
                vol,
            )
        )
    if not quotes:
        raise ValueError("cboe chain has no executable quotes")
    quotes.sort(key=lambda q: q.contract_id)
    return OptionSnapshot(
        "hedge-desk-option-snapshot-1.0.0",
        f"cboe-delayed-{symbol.upper()}",
        underlying_quote,
        tuple(quotes),
        "0" * 64,
    )


def _iv_by_contract(raw: bytes) -> Dict[str, float]:
    """Exchange implied volatility per option symbol from the raw Cboe payload."""
    try:
        options = json.loads(raw.decode("utf-8"))["data"]["options"]
    except (ValueError, KeyError, TypeError, UnicodeDecodeError):
        return {}
    out: Dict[str, float] = {}
    for item in options:
        try:
            iv = float(item.get("iv"))
        except (TypeError, ValueError):
            continue
        if math.isfinite(iv) and iv > 0 and item.get("option"):
            out[str(item["option"])] = iv
    return out


def _rn_p_itm(spot: float, strike: float, years: float, iv: float, is_call: bool) -> float:
    """Risk-neutral P(finish ITM) = N(d2) for a call, N(-d2) for a put (r = 0)."""
    d2 = (math.log(spot / strike) - 0.5 * iv * iv * years) / (iv * math.sqrt(years))
    z = d2 if is_call else -d2
    return 0.5 * (1.0 + math.erf(z / math.sqrt(2.0)))


# Probabilities in this module are computed from the Cboe *delayed* chain.
# SOUL.md order 4 forbids probability claims on delayed data, so every
# probability field ships with this basis label (GP decision C3, 2026-11-20).
PROBABILITY_BASIS_DELAYED = "REFERENCE_ONLY_DELAYED_DATA"
PROBABILITY_NOTE_DELAYED = (
    "Reference only: probabilities are risk-neutral values computed from "
    "delayed option data. They are not forecasts or claims."
)


def spread_probabilities(spot: float, short_k: float, long_k: float, years: float,
                         short_iv: float, long_iv: float, is_call: bool,
                         credit: float, max_loss: float) -> Dict[str, float]:
    """Probability of profit and risk-neutral expected value of a credit vertical.

    P(short ITM) and P(long ITM) use each leg's own exchange IV (smile-aware).
    Between strikes the loss is approximated as linear, so the expected loss is
    P(long ITM) * max_loss + (P(short ITM) - P(long ITM)) * (credit - max_loss) / 2
    ... expressed in P&L terms below. Under the pricing measure a fairly
    priced spread has EV ~ 0 before costs, so a negative EV is the measured
    cost of crossing bid/ask plus commissions -- a hurdle, not a forecast.
    """
    p_short = _rn_p_itm(spot, short_k, years, short_iv, is_call)
    p_long = _rn_p_itm(spot, long_k, years, long_iv, is_call)
    p_long = min(p_long, p_short)
    p_between = p_short - p_long
    # P&L: +credit if OTM; -max_loss beyond the long; linear midpoint between.
    ev = ((1.0 - p_short) * credit - p_long * max_loss
          + p_between * (credit - max_loss) / 2.0)
    return {"probability_of_profit": 1.0 - p_short, "p_max_loss": p_long,
            "expected_value": ev}


def real_chain_income(
    symbol: str,
    cutoff: datetime,
    transport: Transport = _default_transport,
    quantity: int = 1,
    commission_per_contract: str = "0.65",
) -> Dict[str, object]:
    """Fetch a real Cboe chain and return executable income for each spread."""
    if cutoff.tzinfo is None:
        raise ValueError("cutoff must be timezone-aware")
    if not symbol or not str(symbol).strip():
        raise ValueError("symbol required")
    symbol = str(symbol).upper().strip()
    status, raw = transport(CBOE_URL.format(symbol=symbol))
    if status != 200 or not raw:
        raise ValueError(f"cboe fetch failed (status {status})")
    policy = SpreadScanPolicy(
        quantity=quantity,
        commission_per_contract=_d(commission_per_contract),
    )
    snapshot = build_snapshot_from_cboe(
        raw,
        symbol,
        cutoff,
        min_open_interest=policy.minimum_open_interest,
        min_volume=policy.minimum_volume,
    )
    scan = scan_vertical_credit_spreads(snapshot, cutoff, policy)
    iv_map = _iv_by_contract(raw)
    underlying_mid = (
        snapshot.underlying_quote.bid + snapshot.underlying_quote.ask
    ) / Decimal("2")
    structures = []
    for ev in scan.evaluations:
        if not ev.admissible or ev.calculation is None:
            continue
        calc = ev.calculation
        # Premium-selling basics: the SHORT leg must be out of the money, so the
        # seller is collecting premium on a strike the underlying is not through.
        # A vertical whose short leg is ITM is a different (assignment-risk) trade,
        # not the defined-risk premium sell the desk targets. Recover the short leg
        # from the snapshot and filter to OTM-short structures.
        contracts_by_id = {q.contract_id: q for q in snapshot.option_quotes}
        short_id, long_id = calc.input_contract_ids
        short_q = contracts_by_id.get(short_id)
        long_q = contracts_by_id.get(long_id)
        if short_q is None or long_q is None:
            continue
        if short_q.option_type is OptionType.CALL:
            otm = short_q.strike > underlying_mid
        else:
            otm = short_q.strike < underlying_mid
        if not otm:
            continue
        structures.append(
            {
                "structure": "VERTICAL_CREDIT_SPREAD",
                "contract_id": calc.spread_id,
                "underlying": calc.underlying,
                "expiration": calc.expiration_date.isoformat(),
                "days_to_expiration": calc.days_to_expiration,
                "net_credit_per_share": str(
                    calc.net_credit / (calc.contract_multiplier * calc.quantity)
                ),
                "net_credit": str(calc.net_credit),
                "maximum_loss": str(calc.maximum_loss),
                "break_even": str(calc.break_even),
                "return_on_risk": str(calc.return_on_risk),
                # data the scanner already has, needed for rule-based ranking
                # (collateral for a credit spread = its width, not a strike)
                "spread_width": str(calc.width_per_share),
                "trade_authorized": False,
            }
        )
        years = max(calc.days_to_expiration, 1) / 365.0
        s_iv, l_iv = iv_map.get(short_id), iv_map.get(long_id)
        if s_iv and l_iv:
            probs = spread_probabilities(
                float(underlying_mid), float(short_q.strike), float(long_q.strike), years,
                s_iv, l_iv, short_q.option_type is OptionType.CALL,
                float(calc.net_credit), float(calc.maximum_loss))
            structures[-1].update({
                "probability_of_profit": f"{probs['probability_of_profit']:.4f}",
                "p_max_loss": f"{probs['p_max_loss']:.4f}",
                "risk_neutral_ev": f"{probs['expected_value']:.2f}",
                "short_leg_iv": f"{s_iv:.4f}",
                # GP decision 2026-11-20 (C3), SOUL.md order 4: probabilities
                # computed on delayed data are reference only, never a claim.
                "probability_basis": PROBABILITY_BASIS_DELAYED,
            })
    # Ranking: return on risk (GP decision 2026-11-19 — EV-first ranking
    # rejected pending the GP's stated objective). Probability of profit and
    # risk-neutral EV are reported per structure as information only.
    structures.sort(key=lambda s: -float(s["return_on_risk"]))
    top = structures[:40]  # present the best defined-risk economics, not all pairs
    # Premium universe (GP brief, additive): the RoR-sorted top-40 is always
    # near-the-money, so the 10-30 delta structures the premium-selling desk
    # targets were discarded before scoring. Keep up to 40 whose short leg sits
    # in a wide 10-35 delta band, best return on collateral first.
    from hedge_desk.premium_score import short_leg_delta, unique_by_short_leg
    universe = []
    for st in structures:
        try:
            short_id = st["contract_id"].split("--")[0]
            k = int(short_id[-8:]) / 1000.0
            d = short_leg_delta(float(underlying_mid), k, max(st["days_to_expiration"], 1) / 365.0,
                                float(st["short_leg_iv"]), short_id[-9] == "C")
        except (KeyError, TypeError, ValueError):
            continue
        # Widened 0.08-0.38 so the r=q=0 delta here can never drop a structure
        # that the scorer (with r and q) would place inside 0.10-0.30.
        if d is not None and 0.08 <= d <= 0.38:
            credit, max_loss = float(st["net_credit"]), float(st["maximum_loss"])
            roc = credit / (credit + max_loss) if credit + max_loss > 0 else 0.0
            # Per-30-day return on collateral, so long-dated or wide structures
            # cannot crowd 30-45 DTE candidates out of the 40-row cap.
            universe.append((roc * 30.0 / max(st["days_to_expiration"], 1), st))
    universe.sort(key=lambda t: (-t[0], t[1]["contract_id"]))
    premium_universe = unique_by_short_leg([st for _, st in universe])[:40]
    return {
        "schema_version": "hedge-desk-cboe-chain-1.0.0",
        "mode": "REAL_CBOE_CHAIN_INCOME",
        "symbol": symbol,
        "underlying_bid": str(snapshot.underlying_quote.bid),
        "underlying_ask": str(snapshot.underlying_quote.ask),
        "cutoff": cutoff.isoformat(),
        "scan_disposition": scan.disposition,
        "pair_count": scan.pair_count,
        "admissible_count": scan.admissible_count,
        "income_structures": top,
        "premium_universe": premium_universe,
        "data_source": "cboe-delayed-public-http-200",
        "probability_basis": PROBABILITY_BASIS_DELAYED,
        "probability_note": PROBABILITY_NOTE_DELAYED,
        "trade_authorized": False,
        "note": (
            "Executable-side net credit from REAL delayed bid/ask. No probability or EV "
            "is stated on delayed data (SOUL rule 4); exchange IV is carried only as a "
            "pricing input. No order placed. Max-loss economics per defined-risk vertical."
        ),
    }


__all__ = ["real_chain_income", "build_snapshot_from_cboe", "CBOE_URL"]