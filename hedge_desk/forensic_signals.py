"""Desk 5 forensic signals from SEC XBRL company facts (ADR-0010, rollout item F1).

Each signal operationalizes a filing-checkable method from Michael Burry's free *Cassandra
Unchained* posts (paraphrased, linked; nothing reproduced) or standard forensic accounting, and is
computed only from SEC filings:

* every value carries its evidence: XBRL concept, accession number, form, filing date and period;
* annual values come from 10-K filings only, filed on or before ``as_of``; restatements between
  10-Ks are flagged per period and listed per signal;
* each signal stands alone with its benign explanation. There is **no composite score, rank,
  probability or price target** (ADR-0007); ``scan`` returns only the keys in ``SCAN_KEYS``;
* a metric that cannot be computed is ``None`` with a reason in ``missing``; a part that company
  facts cannot support (notes text, segment axes, 8-K exhibits, prices) is listed in
  ``not_computed``. Nothing is estimated or filled in.

Pure functions over an injected ``XbrlResult``: no network call here. Ships dark (no caller) until
the GP enables Desk 5's forensic scan; ``trade_authorized`` is always False.
"""
from __future__ import annotations

from datetime import date
from typing import Dict, List, Optional, Sequence, Tuple

from hedge_desk.data.sec_xbrl import Fact, XbrlResult

MODEL_ID = "desk5-forensic-signals"
MODEL_VERSION = "1.0.0"
BASIS = "RESEARCH_LEAD_FROM_FILINGS_NOT_A_TRADE"
DEFAULT_YEARS = 4
ANNUAL_FORMS = ("10-K", "10-K/A")
YEAR_DAYS = (350, 380)
TREND_BASIS = "first_vs_last_period"

POST_BIG_SAFE = "https://michaeljburry.substack.com/p/big-safe-stocks-ranking-the-stock"
POST_SAY_IT = "https://michaeljburry.substack.com/p/say-it-aint-so-nvidia-on-fire-read"
POST_ASIA = "https://michaeljburry.substack.com/p/how-nvidias-changed-asian-revenue"
POST_GPN = "https://michaeljburry.substack.com/p/trading-post-global-payments-buyout"
POST_EQ = "https://michaeljburry.substack.com/p/trading-post-november-12-2026-enough"
SLOAN_1996 = ("Sloan, R. G. (1996). Do stock prices fully reflect information in accruals and "
              "cash flows about future earnings? The Accounting Review 71(3), 289-315.")

# Ordered fallbacks: companies and years tag the same economic item differently. The concept
# actually used is recorded per period, and a change of concept inside a trended series makes the
# trend NOT_COMPARABLE.
REVENUE = ("Revenues", "RevenueFromContractWithCustomerExcludingAssessedTax", "SalesRevenueNet")
CAPEX = ("PaymentsToAcquirePropertyPlantAndEquipment", "PaymentsToAcquireProductiveAssets")
DA = ("DepreciationDepletionAndAmortization", "DepreciationAndAmortization",
      "DepreciationAmortizationAndAccretionNet", "Depreciation")
FINANCING = ("GuaranteeObligationsMaximumExposure",
             "FinancingReceivableExcludingAccruedInterestBeforeAllowanceForCreditLoss",
             "FinancingReceivableExcludingAccruedInterestAfterAllowanceForCreditLoss")
PURCHASE_OBLIGATION = ("UnrecordedUnconditionalPurchaseObligationBalanceSheetAmount",
                       "PurchaseObligation")
INVENTORY = ("InventoryNet",)
NET_INCOME = ("NetIncomeLoss",)
CFO = ("NetCashProvidedByUsedInOperatingActivities",)
ASSETS = ("Assets",)
RECEIVABLES = ("AccountsReceivableNetCurrent",)
SBC = ("ShareBasedCompensation", "AllocatedShareBasedCompensationExpense")
DEBT = ("LongTermDebt",)          # total long-term debt incl. current portion; no noncurrent mix
CASH = ("CashAndCashEquivalentsAtCarryingValue",)

ALL_CONCEPTS = tuple(sorted(set(REVENUE + CAPEX + DA + FINANCING + PURCHASE_OBLIGATION + INVENTORY
                                + NET_INCOME + CFO + ASSETS + RECEIVABLES + SBC + DEBT + CASH)))

SCAN_KEYS = frozenset({"model", "basis", "as_of", "cik", "entity", "provider", "data_status",
                       "data_reason", "data_fetched_at", "trade_authorized", "fiscal_years",
                       "signals"})
SIGNAL_KEYS = frozenset({"signal", "title", "status", "periods", "trend", "trend_basis",
                         "trend_of", "method", "rationale", "benign_explanation", "not_computed",
                         "concept_changes", "restated_periods", "note"})

Series = Dict[str, Fact]          # fiscal year end -> fact


def _days(start: str, end: str) -> int:
    return (date.fromisoformat(end) - date.fromisoformat(start)).days


def _is_year(start: Optional[str], end: str) -> bool:
    return start is not None and YEAR_DAYS[0] <= _days(start, end) <= YEAR_DAYS[1]


def _annual_one(result: XbrlResult, concept: str, as_of: str, instant: bool) -> Series:
    """One concept's fiscal-year values from 10-K rows only (other forms are dropped BEFORE the
    latest-filing-wins step, so a 10-Q or proxy comparative can never hide the 10-K value)."""
    if result.payload is None:
        return {}
    rows = (result.payload["facts"].get("us-gaap", {}).get(concept, {})
            .get("units", {}).get("USD", []))
    groups: Dict[Tuple[Optional[str], str], List[dict]] = {}
    for r in rows:
        if r.get("form") not in ANNUAL_FORMS or r["filed"] > as_of:
            continue
        start = r.get("start")
        if (start is None) if instant else _is_year(start, r["end"]):
            groups.setdefault((start, r["end"]), []).append(r)
    out: Series = {}
    for (start, end), group in sorted(groups.items(), key=lambda kv: (kv[0][1], kv[0][0] or "")):
        group.sort(key=lambda r: (r["filed"], r["accn"]))
        last = group[-1]
        if end in out:          # two year-long periods ending the same day: keep the first seen
            continue
        out[end] = Fact("us-gaap", concept, "USD", start, end, float(last["val"]), last["accn"],
                        last["form"], last.get("fy"), last.get("fp"), last["filed"],
                        any(r["val"] != last["val"] for r in group[:-1]))
    return out


def annual(result: XbrlResult, concepts: Sequence[str], as_of: str, instant: bool) -> Series:
    """Fiscal-year values from 10-K filings; the first concept in ``concepts`` wins per period."""
    out: Series = {}
    for concept in concepts:
        for end, f in _annual_one(result, concept, as_of, instant).items():
            out.setdefault(end, f)
    return dict(sorted(out.items()))


def evidence(f: Fact) -> dict:
    return {"concept": f.concept, "value": f.val, "unit": f.unit, "period_start": f.start,
            "period_end": f.end, "accession": f.accn, "form": f.form, "filed": f.filed,
            "restated": f.restated}


def _ratio(a: Optional[Fact], b: Optional[Fact]) -> Optional[float]:
    if a is None or b is None or b.val == 0:
        return None
    return round(a.val / b.val, 4)


def trend(values: List[Optional[float]]) -> str:
    """First versus last available value (``TREND_BASIS``); not a fit, not a steady move."""
    vals = [v for v in values if v is not None]
    if len(vals) < 2:
        return "INSUFFICIENT_PERIODS"
    if vals[-1] > vals[0]:
        return "RISING"
    return "FALLING" if vals[-1] < vals[0] else "FLAT"


def concept_changes(*series: Series) -> List[str]:
    """One entry per input series whose concept changes across the periods given."""
    out = []
    for ser in series:
        seen: List[str] = []
        for f in ser.values():
            if f.concept not in seen:
                seen.append(f.concept)
        if len(seen) > 1:
            out.append(" -> ".join(seen))
    return out


def _pick(ser: Series, ends: Sequence[str]) -> Series:
    return {e: ser[e] for e in ends if e in ser}


def _prior_year(ends: Sequence[str], e: str) -> Optional[str]:
    """The fiscal year end about one year before ``e`` (350-380 days), else None."""
    for p in ends:
        if p < e and YEAR_DAYS[0] <= _days(p, e) <= YEAR_DAYS[1]:
            return p
    return None


def _signal(sid: str, title: str, method: dict, benign: str, rationale: str) -> dict:
    return {"signal": sid, "title": title, "status": "NOT_REPORTED", "periods": [],
            "trend": None, "trend_basis": TREND_BASIS, "trend_of": None, "method": method,
            "rationale": rationale, "benign_explanation": benign, "not_computed": [],
            "concept_changes": [], "restated_periods": []}


def _finish(s: dict, trend_of: str, trend_series: Sequence[Series]) -> None:
    """Trend of one metric, NOT_COMPARABLE if any series feeding that metric changed concept."""
    s["trend_of"] = trend_of
    s["concept_changes"] = concept_changes(*trend_series)
    s["trend"] = ("NOT_COMPARABLE_CONCEPT_CHANGED" if s["concept_changes"]
                  else trend([p.get(trend_of) for p in s["periods"]]))
    s["restated_periods"] = sorted({p["fiscal_year_end"] for p in s["periods"]
                                    if any(e["restated"] for e in p["evidence"])})


def _untagged_note(found: Series, concepts: Sequence[str]) -> str:
    """Why a signal is empty: the concept is not tagged in 10-K filings. No silent fallback."""
    if found:
        return "No fiscal year has every input this signal needs in its 10-K filings."
    return (f"{' / '.join(concepts)} not tagged in 10-K filings for these years; the company may "
            "use another concept (for example ProfitLoss, which includes noncontrolling "
            "interests). Nothing is substituted.")


def _set(p: dict, name: str, value, reason: str) -> None:
    """A metric value, or None with its reason in ``p['missing']``."""
    p[name] = value
    if value is None:
        p.setdefault("missing", {})[name] = reason


def depreciation_strain(result: XbrlResult, as_of: str, years: int) -> dict:
    s = _signal("depreciation_strain", "Depreciation strain (capex / D&A)",
                {"post": POST_BIG_SAFE, "summary": "Spending on long-lived assets far above the "
                 "expense recognized for them can flatter earnings, especially when useful lives "
                 "are lengthened."},
                "Capex above D&A is normal for a company that is growing its asset base; it "
                "becomes a concern only with lengthened useful lives or assets that age fast.",
                "A high and rising ratio means assets are added faster than they are expensed.")
    s["not_computed"].append({"part": "useful-life policy changes",
                              "reason": "NOTES_TEXT_NOT_IN_COMPANY_FACTS"})
    capex = annual(result, CAPEX, as_of, instant=False)
    da = annual(result, DA, as_of, instant=False)
    ends = [e for e in capex if e in da][-years:]
    if not ends:
        return s
    for e in ends:
        s["periods"].append({"fiscal_year_end": e, "capex_over_da": _ratio(capex[e], da[e]),
                             "evidence": [evidence(capex[e]), evidence(da[e])]})
    s["status"] = "COMPUTED"
    _finish(s, "capex_over_da", [_pick(capex, ends), _pick(da, ends)])
    return s


def customer_financing(result: XbrlResult, as_of: str, years: int, revenue: Series) -> dict:
    s = _signal("customer_financing", "Customer or vendor financing (vs revenue)",
                {"post": POST_SAY_IT, "summary": "Guarantees or financing extended to customers "
                 "can support reported sales that the customers could not fund themselves."},
                "Financing programmes and guarantees are routine in some industries (equipment, "
                "payments); size and trend against revenue matter more than presence.",
                "A rising share of revenue backed by guarantees or receivable financing.")
    s["not_computed"].append({"part": "related-party commitments",
                              "reason": "NOTES_TEXT_NOT_IN_COMPANY_FACTS"})
    fin = annual(result, FINANCING, as_of, instant=True)
    ends = [e for e in list(revenue)[-years:] if e in fin]
    if not ends:
        s["note"] = ("No guarantee or financing-receivable amount is tagged in company facts; "
                     "check the guarantees and commitments notes of the 10-K.")
        return s
    for e in ends:
        s["periods"].append({"fiscal_year_end": e, "over_revenue": _ratio(fin[e], revenue[e]),
                             "evidence": [evidence(fin[e]), evidence(revenue[e])]})
    s["status"] = "COMPUTED"
    _finish(s, "over_revenue", [_pick(fin, ends), _pick(revenue, ends)])
    return s


def commitment_overhang(result: XbrlResult, as_of: str, years: int, revenue: Series) -> dict:
    s = _signal("commitment_overhang", "Commitment overhang (purchase obligations)",
                {"post": POST_SAY_IT, "summary": "Large non-cancellable supply commitments can "
                 "turn into write-downs if demand slows."},
                "Purchase commitments are how a supplier secures capacity in a tight market; "
                "they are a risk only if demand falls short of them.",
                "Obligations that grow faster than revenue or inventory.")
    po = annual(result, PURCHASE_OBLIGATION, as_of, instant=True)
    inv = annual(result, INVENTORY, as_of, instant=True)
    ends = [e for e in list(revenue)[-years:] if e in po]
    if not ends:
        s["note"] = "No purchase-obligation amount is tagged in company facts for these years."
        return s
    for e in ends:
        p = {"fiscal_year_end": e, "evidence": [evidence(po[e]), evidence(revenue[e])]}
        _set(p, "over_revenue", _ratio(po[e], revenue[e]), "REVENUE_ZERO")
        _set(p, "over_inventory", _ratio(po[e], inv.get(e)),
             "NO_INVENTORY_TAGGED" if e not in inv else "INVENTORY_ZERO")
        if e in inv:
            p["evidence"].append(evidence(inv[e]))
        s["periods"].append(p)
    s["status"] = "COMPUTED"
    _finish(s, "over_revenue", [_pick(po, ends), _pick(revenue, ends)])
    return s


def disclosure_change() -> dict:
    s = _signal("disclosure_change", "Disclosure change (segment or geographic basis)",
                {"post": POST_ASIA, "summary": "A change in how revenue is split by geography or "
                 "segment can hide a shift the old basis would have shown."},
                "Companies re-segment after reorganizations or acquisitions, and the SEC's rules "
                "allow it with recast comparatives.",
                "A basis change between consecutive filings without a recast or a clear reason.")
    s["status"] = "NOT_FROM_COMPANY_FACTS"
    s["not_computed"].append({"part": "segment and geographic axes",
                              "reason": "DIMENSIONAL_DATA_NOT_IN_COMPANY_FACTS"})
    return s


def adjusted_earnings_gap(result: XbrlResult, as_of: str, years: int, revenue: Series) -> dict:
    s = _signal("adjusted_earnings_gap", "Adjusted-earnings gap (GAAP side)",
                {"post": POST_GPN, "summary": "A wide gap between adjusted and GAAP earnings, "
                 "with GAAP losses and heavy net debt, deserves scrutiny of what is adjusted."},
                "Adjustments for acquisition amortization or one-off items can be legitimate; "
                "the question is whether they recur every year.",
                "GAAP net loss or falling GAAP income alongside rising debt.")
    s["not_computed"] += [
        {"part": "non-GAAP earnings", "reason": "8K_EXHIBIT_99_NOT_IN_COMPANY_FACTS"},
        {"part": "net debt / market cap", "reason": "NEEDS_PRICE_INPUT"},
        {"part": "marketable securities and short-term borrowings in net debt",
         "reason": "NOT_INCLUDED_IN_LONG_TERM_DEBT_MINUS_CASH"}]
    ni = annual(result, NET_INCOME, as_of, instant=False)
    debt = annual(result, DEBT, as_of, instant=True)
    cash = annual(result, CASH, as_of, instant=True)
    ends = [e for e in list(revenue)[-years:] if e in ni]
    if not ends:
        s["note"] = _untagged_note(ni, NET_INCOME)
        return s
    for e in ends:
        p = {"fiscal_year_end": e, "gaap_net_income": ni[e].val, "gaap_net_loss": ni[e].val < 0,
             "evidence": [evidence(ni[e])] + [evidence(x[e]) for x in (debt, cash) if e in x],
             "long_term_debt_minus_cash_definition":
                 "LongTermDebt (incl. current portion) - CashAndCashEquivalentsAtCarryingValue"}
        _set(p, "long_term_debt_minus_cash",
             (debt[e].val - cash[e].val) if (e in debt and e in cash) else None,
             "NO_LONG_TERM_DEBT_TAGGED" if e not in debt else "NO_CASH_TAGGED")
        s["periods"].append(p)
    s["status"] = "PARTIAL"
    _finish(s, "gaap_net_income", [_pick(ni, ends)])
    return s


def earnings_quality(result: XbrlResult, as_of: str, years: int, revenue: Series) -> dict:
    s = _signal("earnings_quality", "Earnings quality (accruals, DSO, inventory, SBC)",
                {"post": POST_EQ, "summary": "Earnings not backed by cash, receivables or "
                 "inventory outgrowing sales, and stock pay that eats free cash flow.",
                 "reference": SLOAN_1996},
                "Fast growth raises receivables and inventory legitimately; SBC is high in "
                "young technology firms. Read each against the business's growth.",
                "Positive and rising accruals; DSO or inventory growth above revenue growth.")
    ni = annual(result, NET_INCOME, as_of, instant=False)
    cfo = annual(result, CFO, as_of, instant=False)
    assets = annual(result, ASSETS, as_of, instant=True)
    ar = annual(result, RECEIVABLES, as_of, instant=True)
    inv = annual(result, INVENTORY, as_of, instant=True)
    sbc = annual(result, SBC, as_of, instant=False)
    capex = annual(result, CAPEX, as_of, instant=False)
    fys = list(revenue)
    ends = [e for e in fys[-years:] if e in ni and e in cfo]
    if not ends:
        s["note"] = _untagged_note(ni, NET_INCOME) if not ni else _untagged_note(cfo, CFO)
        return s
    s["note"] = ("DSO uses year-end receivables (average receivables is the textbook basis), so "
                 "a fast-growing company reads high. FCF = operating cash flow - capex.")
    for e in ends:
        prev = _prior_year(fys, e)
        p: dict = {"fiscal_year_end": e, "evidence": [evidence(revenue[e]), evidence(ni[e]),
                                                      evidence(cfo[e])]}
        if prev is None:
            _set(p, "accruals_ratio", None, "NO_PRIOR_FISCAL_YEAR")
        elif e not in assets or prev not in assets:
            _set(p, "accruals_ratio", None, "NO_ASSETS_TAGGED")
        else:
            avg = (assets[e].val + assets[prev].val) / 2
            _set(p, "accruals_ratio", round((ni[e].val - cfo[e].val) / avg, 4) if avg else None,
                 "ASSETS_ZERO")
            p["evidence"] += [evidence(assets[e]), evidence(assets[prev])]
        if e in ar and revenue[e].val:
            _set(p, "dso_days_year_end", round(ar[e].val / revenue[e].val * 365, 1), "")
            p["evidence"].append(evidence(ar[e]))
        else:
            _set(p, "dso_days_year_end", None,
                 "NO_RECEIVABLES_TAGGED" if e not in ar else "REVENUE_ZERO")
        if e not in inv:
            _set(p, "inventory_growth_minus_revenue_growth", None, "NO_INVENTORY_TAGGED")
        elif prev is None or prev not in inv:
            _set(p, "inventory_growth_minus_revenue_growth", None, "NO_PRIOR_FISCAL_YEAR")
        elif not inv[prev].val or not revenue[prev].val:
            _set(p, "inventory_growth_minus_revenue_growth", None, "PRIOR_YEAR_ZERO")
        else:
            _set(p, "inventory_growth_minus_revenue_growth",
                 round(inv[e].val / inv[prev].val - revenue[e].val / revenue[prev].val, 4), "")
            p["evidence"] += [evidence(inv[e]), evidence(inv[prev]), evidence(revenue[prev])]
        if e not in sbc:
            _set(p, "sbc_over_revenue", None, "NO_SBC_TAGGED")
            _set(p, "sbc_over_fcf", None, "NO_SBC_TAGGED")
        else:
            p["evidence"].append(evidence(sbc[e]))
            _set(p, "sbc_over_revenue", _ratio(sbc[e], revenue[e]), "REVENUE_ZERO")
            if e not in capex:
                p["fcf"] = None
                _set(p, "sbc_over_fcf", None, "NO_CAPEX_TAGGED")
            else:
                p["evidence"].append(evidence(capex[e]))
                p["fcf"] = cfo[e].val - capex[e].val
                _set(p, "sbc_over_fcf",
                     round(sbc[e].val / p["fcf"], 4) if p["fcf"] > 0 else None,
                     "FCF_NOT_POSITIVE")
        s["periods"].append(p)
    s["status"] = "COMPUTED"
    _finish(s, "accruals_ratio", [_pick(ni, ends), _pick(cfo, ends), _pick(assets, ends)])
    return s


def narrative_premium() -> dict:
    s = _signal("narrative_premium", "Narrative premium (multiple vs own history)",
                {"post": POST_BIG_SAFE, "summary": "A valuation multiple far above the company's "
                 "own history and fundamentals rests on the story more than the numbers."},
                "A higher multiple can be earned by faster, durable growth or higher margins.",
                "The multiple well above its own history without a matching change in growth.")
    s["status"] = "NEEDS_PRICE_INPUT"
    s["not_computed"].append({"part": "valuation multiple", "reason": "NEEDS_PRICE_INPUT"})
    return s


def scan(result: XbrlResult, as_of: str, years: int = DEFAULT_YEARS) -> dict:
    """All seven signals for one company, point-in-time at ``as_of``. Never a composite."""
    if not isinstance(years, int) or isinstance(years, bool) or not 1 <= years <= 10:
        raise ValueError("years must be an int in [1, 10]")
    try:
        date.fromisoformat(as_of)
    except (TypeError, ValueError):
        raise ValueError("as_of must be YYYY-MM-DD") from None
    out = {"model": f"{MODEL_ID} {MODEL_VERSION}", "basis": BASIS, "as_of": as_of,
           "cik": result.cik, "entity": result.entity, "provider": result.provider,
           "data_status": result.status, "data_reason": result.reason,
           "data_fetched_at": result.fetched_at, "trade_authorized": False,
           "fiscal_years": [], "signals": []}
    if result.payload is None:
        out["signals"] = [dict(_signal(sid, sid, {}, "", ""), status="DATA_UNAVAILABLE",
                               note=f"SEC company facts {result.status}: {result.reason}")
                          for sid in SIGNAL_IDS]
        return out
    revenue = annual(result, REVENUE, as_of, instant=False)
    out["fiscal_years"] = list(revenue)[-years:]
    out["signals"] = [
        depreciation_strain(result, as_of, years),
        customer_financing(result, as_of, years, revenue),
        commitment_overhang(result, as_of, years, revenue),
        disclosure_change(),
        adjusted_earnings_gap(result, as_of, years, revenue),
        earnings_quality(result, as_of, years, revenue),
        narrative_premium(),
    ]
    return out


SIGNAL_IDS: Tuple[str, ...] = ("depreciation_strain", "customer_financing", "commitment_overhang",
                               "disclosure_change", "adjusted_earnings_gap", "earnings_quality",
                               "narrative_premium")

__all__ = ["ALL_CONCEPTS", "BASIS", "MODEL_ID", "MODEL_VERSION", "SCAN_KEYS", "SIGNAL_IDS",
           "SIGNAL_KEYS", "annual", "concept_changes", "scan", "trend"]
