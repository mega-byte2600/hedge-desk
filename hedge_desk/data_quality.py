"""Data-quality monitor: loud alerts when a source is down, stale, or missing.

Handoff 2026-09-26 gap #3. The FRED "1.0" poisoning and the FRED CSV hang both
showed the same gap: a source can fail silently and the dashboard just says
BLOCKED without saying why, for how long, or what to do. This module scans
the nightly AM report and produces a structured quality assessment with
severity levels that the dashboard surfaces prominently.

Severity:
- OK: source is current and healthy.
- STALE: source has data but it's older than expected (e.g., prior-day close).
- DOWN: source failed this run (BLOCKED, QUARANTINE, transport failure).
- MISSING: source section absent from the report entirely.

This is a pure, deterministic helper (no network): it reads the report dict
and returns a schema-versioned quality summary. No orders, no probabilities,
no Risk of Ruin — just honest source health.
"""

from __future__ import annotations

from datetime import date
from typing import Dict, List

QUALITY_VERSION = "hedge-desk-data-quality-1.2.0"

# Severity levels, ordered by urgency.
SEV_OK = "OK"
SEV_STALE = "STALE"
SEV_DOWN = "DOWN"
SEV_MISSING = "MISSING"


def _alert(
    source: str,
    severity: str,
    message: str,
    detail: str = "",
) -> Dict[str, str]:
    """Build one quality alert dict."""
    return {
        "source": source,
        "severity": severity,
        "message": message,
        "detail": detail,
    }


def _check_fred_section(
    section: Dict, name: str, label: str, check_date: date | None = None
) -> Dict[str, str]:
    """Check a FRED-backed section (macro_environment, rates_environment).

    F9: a section is OK only when it is present, unblocked, AND its data
    date is verifiable and fresh — certifying the mode label alone let a
    section dated tomorrow (F4) or days stale pass as current. A missing or
    unparseable ``as_of``, a future-dated ``as_of``, or data more than four
    calendar days old (past a long weekend) is STALE.
    """
    if not section:
        return _alert(
            label, SEV_MISSING,
            f"{label} section missing from report",
            "The nightly batch did not produce this section at all.",
        )
    mode = section.get("mode", "")
    if mode == "BLOCKED":
        blocked = section.get("blocked", [])
        reason = section.get("reason", "unknown")
        return _alert(
            label, SEV_DOWN,
            f"{label} BLOCKED: {', '.join(blocked) if blocked else 'all series'}",
            f"Reason: {reason}. FRED CSV hangs on this network; "
            "set FRED_API_KEY for the official JSON API fallback.",
        )
    # OK only with a verifiable, fresh data date.
    as_of = section.get("as_of", "unknown")
    try:
        as_of_date = date.fromisoformat(str(as_of))
    except ValueError:
        return _alert(
            label, SEV_STALE,
            f"{label} as_of {as_of!r} is not a date — freshness unverifiable",
            "The section reports no usable data date; treat it as stale "
            "until the batch stamps one.",
        )
    today = check_date or date.today()
    if as_of_date > today:
        return _alert(
            label, SEV_STALE,
            f"{label} as_of {as_of} is in the future (check date {today})",
            "A future-dated section means the run stamped the wall clock "
            "instead of the data date; do not trust it as current.",
        )
    if (today - as_of_date).days > 4:
        return _alert(
            label, SEV_STALE,
            f"{label} stale: data as of {as_of}, check date {today}",
            "Data is more than four calendar days old — past a long "
            "weekend. The batch has not refreshed this section.",
        )
    return _alert(
        label, SEV_OK,
        f"{label} current as of {as_of}",
        "",
    )


def _check_eod(report: Dict) -> Dict[str, str]:
    """Check EOD equities batch (Yahoo/Stooq)."""
    freshness = report.get("data_freshness", {})
    batch_status = report.get("eod_batch_status", "")
    if not freshness:
        return _alert(
            "EOD", SEV_MISSING,
            "EOD freshness section missing from report",
            "",
        )
    is_current = freshness.get("is_current", False)
    as_of = freshness.get("as_of", "unknown")
    expected = freshness.get("expected_trading_day", "unknown")

    # Check for fallback usage in source results.
    for sr in report.get("eod_source_results", []):
        # source_results don't carry source_id; check artifacts if present.
        pass

    if batch_status and "READY" not in batch_status:
        failed = sorted(
            f"{sr.get('symbol')}({','.join(sr.get('reason_codes') or []) or sr.get('status')})"
            for sr in report.get("eod_source_results", [])
            if isinstance(sr, dict) and sr.get("status") not in (None, "PASS")
        )
        failed_note = f" Failed: {', '.join(failed)}." if failed else ""
        return _alert(
            "EOD", SEV_DOWN,
            f"EOD batch not ready: {batch_status}",
            f"As of {as_of}, expected {expected}.{failed_note}",
        )
    if not is_current:
        return _alert(
            "EOD", SEV_STALE,
            f"EOD stale: running on {as_of}, expected {expected}",
            "Source has not published today's close yet; using prior trading day.",
        )
    return _alert(
        "EOD", SEV_OK,
        f"EOD current: {as_of} close",
        "",
    )


def _check_section_present(
    report: Dict, key: str, label: str
) -> Dict[str, str]:
    """Generic check: section exists and isn't empty/BLOCKED."""
    section = report.get(key)
    if not section:
        return _alert(
            label, SEV_MISSING,
            f"{label} section missing from report",
            "",
        )
    if isinstance(section, dict):
        mode = section.get("mode", "")
        if mode == "BLOCKED":
            return _alert(
                label, SEV_DOWN,
                f"{label} BLOCKED",
                section.get("reason", "") or section.get("note", ""),
            )
        if "mode" not in section:
            # Per-key shape, e.g. {"SPY": {"mode": "BLOCKED", "reason": ...}}.
            # A section is only OK when its entries are OK: a present-but-all-
            # BLOCKED section reported "present" before (ENGINEERING_LESSONS
            # rule 2: a check that passes for the wrong reason).
            entries = {k: v for k, v in section.items() if isinstance(v, dict) and "mode" in v}
            blocked = sorted(k for k, v in entries.items() if v.get("mode") == "BLOCKED")
            if blocked:
                reasons = sorted({str(entries[k].get("reason") or "unspecified") for k in blocked})
                return _alert(
                    label, SEV_DOWN,
                    f"{label} BLOCKED for {len(blocked)} of {len(entries)}",
                    f"Blocked: {', '.join(blocked)}. Reasons: {'; '.join(reasons)}.",
                )
            if section and not entries:
                return _alert(label, SEV_MISSING, f"{label} has no evaluable entries", "")
    return _alert(label, SEV_OK, f"{label} present", "")


def quality_report(report: Dict, as_of: date | None = None) -> Dict[str, object]:
    """Scan a nightly AM report and return a data-quality summary.

    Returns a schema-versioned dict with per-source alerts and an overall
    status. The dashboard surfaces DOWN/STALE/MISSING alerts prominently;
    OK sources are listed quietly.
    """
    check_date = (as_of or date.today()).isoformat()
    check_day = date.fromisoformat(check_date)
    alerts: List[Dict[str, str]] = []

    # FRED-backed sections (the ones that failed on 2026-09-26).
    alerts.append(
        _check_fred_section(
            report.get("macro_environment", {}),
            "macro_environment",
            "Macro/FRED",
            check_day,
        )
    )
    alerts.append(
        _check_fred_section(
            report.get("rates_environment", {}),
            "rates_environment",
            "Rates/FRED",
            check_day,
        )
    )

    # EOD equities.
    alerts.append(_check_eod(report))

    # Other desks: present and not BLOCKED.
    alerts.append(_check_section_present(report, "oil_market", "Oil/WTI"))
    alerts.append(_check_section_present(report, "earnings_actuals", "Earnings/SEC"))
    alerts.append(_check_section_present(report, "chain_income", "Options/Cboe"))
    if "cash_secured_put_scan" in report:
        alerts.append(
            _check_section_present(report, "cash_secured_put_scan", "Options/CSP scan")
        )

    # Overall status: worst severity wins.
    severity_rank = {SEV_OK: 0, SEV_STALE: 1, SEV_DOWN: 2, SEV_MISSING: 3}
    worst = SEV_OK
    for a in alerts:
        if severity_rank[a["severity"]] > severity_rank[worst]:
            worst = a["severity"]

    loud = [a for a in alerts if a["severity"] != SEV_OK]

    return {
        "schema_version": QUALITY_VERSION,
        "as_of": check_date,
        "overall": worst,
        "alert_count": len(loud),
        "alerts": alerts,
        "loud_alerts": loud,
        "summary": (
            f"{len(loud)} data-quality alert(s): "
            + ", ".join(f"{a['source']}={a['severity']}" for a in loud)
            if loud
            else "All data sources OK."
        ),
    }
