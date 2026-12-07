"""Desk 5 forensic signals from SEC XBRL company facts (ADR-0010, rollout item F1).

Each signal operationalizes a filing-checkable method from Michael Burry's free *Cassandra
Unchained* posts (paraphrased, linked; nothing reproduced) or standard forensic accounting, and is
computed only from SEC filings:

* every value carries its evidence: XBRL concept, accession number, form, filing date and period;
* only facts filed on or before ``as_of`` are used (``sec_xbrl.concept_series``), restatements
  are flagged;
* each signal stands alone with its benign explanation. There is **no composite score, rank,
  probability or price target** (ADR-0007); ``scan`` never returns one;
* a part that company facts cannot support (notes text, segment axes, 8-K exhibits, prices) is
  listed under ``not_computed`` with the reason. Nothing is estimated or filled in.

Pure functions over an injected ``XbrlResult``: no network call here. Ships dark (no caller) until
the GP enables Desk 5's forensic scan; ``trade_authorized`` is always False.
"""
from __future__ import annotations

from datetime import date
from typing import Dict, List, Optional, Sequence, Tuple

from hedge_desk.data.sec_xbrl import Fact, XbrlResult, concept_series

MODEL_ID = "desk5-forensic-signals"
MODEL_VERSION = "1.0.0"
BASIS = "RESEARCH_LEAD_FROM_FILINGS_NOT_A_TRADE"
DEFAULT_YEARS = 4

POST_BIG_SAFE = "https://michaeljburry.substack.com/p/big-safe-stocks-ranking-the-stock"
POST_SAY_IT = "https://michaeljburry.substack.com/p/say-it-aint-so-nvidia-on-fire-read"
POST_ASIA = "https://michaeljburry.substack.com/p/how-nvidias-changed-asian-revenue"
POST_GPN = "https://michaeljburry.substack.com/p/trading-post-global-payments-buyout"
POST_EQ = "https://michaeljburry.substack.com/p/trading-post-november-12-2026-enough"
SLOAN_1996 = ("Sloan, R. G. (1996). Do stock prices fully reflect information in accruals and "
              "cash flows about future earnings? The Accounting Review 71(3), 289-315.")

# Ordered fallbacks: companies and years tag the same economic item differently. The concept
# actually used is recorded per period, and a change of concept inside a series is flagged.
REVENUE = ("Revenues", "RevenueFromContractWithCustomerExcludingAssessedTax",
           "SalesRevenueNet")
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
DEBT = ("LongTermDebt", "LongTermDebtNoncurrent")
CASH = ("CashAndCashEquivalentsAtCarryingValue",)

ALL_CONCEPTS = tuple(sorted(set(REVENUE + CAPEX + DA + FINANCING + PURCHASE_OBLIGATION + INVENTORY
                                + NET_INCOME + CFO + ASSETS + RECEIVABLES + SBC + DEBT + CASH)))

Series = Dict[str, Fact]          # fiscal year end -> fact


def _days(start: str, end: str) -> int:
    return (date.fromisoformat(end) - date.fromisoformat(start)).days


def annual(result: XbrlResult, concepts: Sequence[str], as_of: str, instant: bool) -> Series:
    """Fiscal-year values from 10-K filings, first concept in ``concepts`` wins per period.

    Durations must span a fiscal year (350-380 days); instants have no start date."""
    out: Series = {}
    for concept in concepts:
        for f in concept_series(result, "us-gaap", concept, "USD", as_of):
            if not f.form.startswith("10-K") or f.end in out:
                continue
            if instant and f.start is None:
                out[f.end] = f
            elif not instant and f.start is not None and 350 <= _days(f.start, f.end) <= 380:
                out[f.end] = f
    return dict(sorted(out.items()))


def evidence(f: Fact) -> dict:
    return {"concept": f.concept, "value": f.val, "unit": f.unit, "period_start": f.start,
            "period_end": f.end, "accession": f.accn, "form": f.form, "filed": f.filed,
            "restated": f.restated}


def _ratio(a: Optional[Fact], b: Optional[Fact]) -> Optional[float]:
    if a is None or b is None or b.val == 0:
        return None
    return round(a.val / b.val, 4)


def _trend(values: List[Optional[float]]) -> str:
    vals = [v for v in values if v is not None]
    if len(vals) < 2:
        return "INSUFFICIENT_PERIODS"
    if vals[-1] > vals[0]:
        return "RISING"
    return "FALLING" if vals[-1] < vals[0] else "FLAT"


def _concept_changed(*series: Series) -> List[str]:
    """One entry per input series whose concept changes across the periods shown."""
    out = []
    for ser in series:
        seen: List[str] = []
        for f in ser.values():
            if f.concept not in seen:
                seen.append(f.concept)
        if len(seen) > 1:
            out.append(" -> ".join(seen))
    return out


def _finish(s: dict, values: List[Optional[float]]) -> None:
    """Trend from first to last period, unless the underlying concept changed in between."""
    s["trend"] = ("NOT_COMPARABLE_CONCEPT_CHANGED" if s["concept_changes"] else _trend(values))


def _signal(sid: str, title: str, method: dict, benign: str, rationale: str) -> dict:
    return {"signal": sid, "title": title, "status": "NOT_REPORTED", "periods": [],
            "trend": None, "method": method, "rationale": rationale,
            "benign_explanation": benign, "not_computed": [], "concept_changes": []}


def _fiscal_years(revenue: Series, years: int) -> List[str]:
    return list(revenue)[-years:]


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
    ends = [e for e in _fiscal_years(capex, years + 2) if e in da][-years:]
    if not ends:
        return s
    for e in ends:
        s["periods"].append({"fiscal_year_end": e, "capex_over_da": _ratio(capex[e], da[e]),
                             "evidence": [evidence(capex[e]), evidence(da[e])]})
    s["status"] = "COMPUTED"
    s["concept_changes"] = _concept_changed({e: capex[e] for e in ends}, {e: da[e] for e in ends})
    _finish(s, [p["capex_over_da"] for p in s["periods"]])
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
    ends = [e for e in _fiscal_years(revenue, years) if e in fin]
    if not ends:
        s["note"] = ("No guarantee or financing-receivable amount is tagged in company facts; "
                     "check the guarantees and commitments notes of the 10-K.")
        return s
    for e in ends:
        s["periods"].append({"fiscal_year_end": e, "over_revenue": _ratio(fin[e], revenue[e]),
                             "evidence": [evidence(fin[e]), evidence(revenue[e])]})
    s["status"] = "COMPUTED"
    s["concept_changes"] = _concept_changed({e: fin[e] for e in ends})
    _finish(s, [p["over_revenue"] for p in s["periods"]])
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
    ends = [e for e in _fiscal_years(revenue, years) if e in po]
    if not ends:
        s["note"] = "No purchase-obligation amount is tagged in company facts for these years."
        return s
    for e in ends:
        ev = [evidence(po[e]), evidence(revenue[e])] + ([evidence(inv[e])] if e in inv else [])
        s["periods"].append({"fiscal_year_end": e, "over_revenue": _ratio(po[e], revenue[e]),
                             "over_inventory": _ratio(po[e], inv.get(e)), "evidence": ev})
    s["status"] = "COMPUTED"
    s["concept_changes"] = _concept_changed({e: po[e] for e in ends})
    _finish(s, [p["over_revenue"] for p in s["periods"]])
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
                "GAAP net loss or falling GAAP income alongside rising net debt.")
    s["not_computed"] += [{"part": "non-GAAP earnings", "reason": "8K_EXHIBIT_99_NOT_IN_COMPANY_FACTS"},
                          {"part": "net debt / market cap", "reason": "NEEDS_PRICE_INPUT"}]
    ni = annual(result, NET_INCOME, as_of, instant=False)
    debt = annual(result, DEBT, as_of, instant=True)
    cash = annual(result, CASH, as_of, instant=True)
    ends = [e for e in _fiscal_years(revenue, years) if e in ni]
    if not ends:
        return s
    for e in ends:
        nd = (debt[e].val - cash[e].val) if (e in debt and e in cash) else None
        ev = [evidence(ni[e])] + [evidence(x[e]) for x in (debt, cash) if e in x]
        s["periods"].append({"fiscal_year_end": e, "gaap_net_income": ni[e].val,
                             "gaap_net_loss": ni[e].val < 0, "net_debt": nd, "evidence": ev})
    s["status"] = "PARTIAL"
    s["concept_changes"] = _concept_changed({e: ni[e] for e in ends},
                                            {e: debt[e] for e in ends if e in debt})
    _finish(s, [p["gaap_net_income"] for p in s["periods"]])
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
        return s
    for e in ends:
        i = fys.index(e)
        prev = fys[i - 1] if i > 0 else None
        p: dict = {"fiscal_year_end": e, "evidence": [evidence(revenue[e]), evidence(ni[e]),
                                                      evidence(cfo[e])]}
        if prev and e in assets and prev in assets:
            avg = (assets[e].val + assets[prev].val) / 2
            p["accruals_ratio"] = round((ni[e].val - cfo[e].val) / avg, 4) if avg else None
            p["evidence"] += [evidence(assets[e]), evidence(assets[prev])]
        else:
            p["accruals_ratio"] = None
        if e in ar and revenue[e].val:
            p["dso_days_year_end"] = round(ar[e].val / revenue[e].val * 365, 1)
            p["evidence"].append(evidence(ar[e]))
        else:
            p["dso_days_year_end"] = None
        if prev and e in inv and prev in inv and inv[prev].val and revenue[prev].val:
            p["inventory_growth_minus_revenue_growth"] = round(
                inv[e].val / inv[prev].val - revenue[e].val / revenue[prev].val, 4)
            p["evidence"] += [evidence(inv[e]), evidence(inv[prev]), evidence(revenue[prev])]
        else:
            p["inventory_growth_minus_revenue_growth"] = None
        if e in sbc:
            p["sbc_over_revenue"] = _ratio(sbc[e], revenue[e])
            fcf = cfo[e].val - capex[e].val if e in capex else None
            p["sbc_over_fcf"] = round(sbc[e].val / fcf, 4) if fcf and fcf > 0 else None
            p["evidence"].append(evidence(sbc[e]))
            if e in capex:
                p["evidence"].append(evidence(capex[e]))
        else:
            p["sbc_over_revenue"] = p["sbc_over_fcf"] = None
        s["periods"].append(p)
    s["status"] = "COMPUTED"
    s["concept_changes"] = _concept_changed({e: sbc[e] for e in ends if e in sbc},
                                            {e: capex[e] for e in ends if e in capex})
    s["trend_of"] = "accruals_ratio"
    _finish(s, [p["accruals_ratio"] for p in s["periods"]])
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
    out = {"model": f"{MODEL_ID} {MODEL_VERSION}", "basis": BASIS, "as_of": as_of,
           "cik": result.cik, "entity": result.entity, "provider": result.provider,
           "data_status": result.status, "data_reason": result.reason,
           "data_fetched_at": result.fetched_at, "trade_authorized": False, "signals": []}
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

__all__ = ["ALL_CONCEPTS", "BASIS", "MODEL_ID", "MODEL_VERSION", "SIGNAL_IDS", "annual", "scan"]
