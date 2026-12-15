"""Deterministic tests for the SEC EDGAR submissions cache service (Desk 5).

The service is fail-closed: an unmapped ticker reports CIK_UNMAPPED, a failed
or malformed SEC response reports BLOCKED, and a watchlist issuer with no
recent allowlisted forms reports LIVE_NO_RECENT_FORMS. It must never invent a
filing. All network and threading seams are patched; no live SEC call is made.
"""

from time import monotonic
from unittest.mock import patch

import pytest

from hedge_desk import sec_filings_service as svc


@pytest.fixture(autouse=True)
def reset_service_state():
    svc._snapshot = {}
    svc._built_at = 0.0
    svc._refreshing = False
    yield
    svc._snapshot = {}
    svc._built_at = 0.0
    svc._refreshing = False


def _payload(forms, name="Microsoft Corporation", items=None):
    count = len(forms)
    return {
        "name": name,
        "filings": {"recent": {
            "form": list(forms),
            "filingDate": [f"2026-11-{day:02d}" for day in range(1, count + 1)],
            "reportDate": ["2026-09-30"] * count,
            "accessionNumber": [f"0000789019-26-{index:06d}" for index in range(count)],
            "primaryDocument": [f"doc-{index}.htm" for index in range(count)],
            "items": list(items) if items is not None else [""] * count,
        }},
    }


# --- _extract_filings -------------------------------------------------------


def test_extract_rejects_malformed_recent_fields():
    with pytest.raises(ValueError, match="malformed"):
        svc._extract_filings("MSFT", {"name": "Microsoft", "filings": {"recent": {"form": ["10-K"]}}})
    payload = _payload(["10-K"])
    payload["filings"]["recent"]["filingDate"] = "2026-11-01"  # not a list
    with pytest.raises(ValueError, match="malformed"):
        svc._extract_filings("MSFT", payload)
    with pytest.raises(ValueError, match="malformed"):
        svc._extract_filings("MSFT", {})


def test_extract_skips_unallowlisted_forms_and_incomplete_rows():
    payload = _payload(["4", "10-Q", "10-K", "8-K"])
    recent = payload["filings"]["recent"]
    recent["accessionNumber"][2] = ""      # 10-K row: no accession -> skipped
    recent["primaryDocument"][3] = None    # 8-K row: no document -> skipped
    result = svc._extract_filings("MSFT", payload)
    assert [row["form"] for row in result["filings"]] == ["10-Q"]
    assert result["status"] == "LIVE"


def test_extract_tolerates_non_list_items_and_non_string_report_date():
    payload = _payload(["10-Q"])
    payload["filings"]["recent"]["items"] = "2.02"  # not a list
    payload["filings"]["recent"]["reportDate"] = [None]
    row = svc._extract_filings("MSFT", payload)["filings"][0]
    assert row["items"] == ""
    assert row["report_date"] == ""


def test_extract_caps_at_five_filings():
    result = svc._extract_filings("MSFT", _payload(["8-K"] * 9))
    assert len(result["filings"]) == 5
    assert all(row["catalyst_evidence"] == "SEC_FILING_EVENT_LEAD" for row in result["filings"])


def test_extract_stops_at_shortest_column():
    payload = _payload(["10-K", "10-Q", "8-K"])
    payload["filings"]["recent"]["primaryDocument"] = ["only.htm"]
    result = svc._extract_filings("MSFT", payload)
    assert [row["form"] for row in result["filings"]] == ["10-K"]


# --- _refresh ---------------------------------------------------------------


def test_refresh_unmapped_symbol_never_calls_sec():
    with patch.object(svc, "sec_submissions") as fetch:
        svc._refresh(("ZZZZ",))
    fetch.assert_not_called()
    assert svc._snapshot["ZZZZ"] == {"status": "CIK_UNMAPPED", "filings": []}
    assert svc._refreshing is False


def test_refresh_publishes_live_filings_with_mapped_cik():
    with patch.object(svc, "sec_submissions", return_value=_payload(["10-Q"])) as fetch:
        svc._refresh(("MSFT",))
    fetch.assert_called_once_with(svc.CIK_BY_TICKER["MSFT"], retries=0)
    record = svc._snapshot["MSFT"]
    assert record["status"] == "LIVE"
    assert record["company_name"] == "Microsoft Corporation"
    assert record["filings"][0]["url"].startswith(
        "https://www.sec.gov/Archives/edgar/data/789019/"
    )
    assert svc._built_at > 0.0
    assert svc._refreshing is False


def test_refresh_no_allowlisted_forms_is_live_but_empty():
    with patch.object(svc, "sec_submissions", return_value=_payload(["4", "SC 13G"])):
        svc._refresh(("MSFT",))
    assert svc._snapshot["MSFT"] == {
        "status": "LIVE_NO_RECENT_FORMS",
        "company_name": "Microsoft Corporation",
        "filings": [],
    }


def test_refresh_blocked_on_fetch_failure_and_malformed_payload():
    with patch.object(svc, "sec_submissions", side_effect=RuntimeError("SEC 403")):
        svc._refresh(("MSFT",))
    assert svc._snapshot["MSFT"] == {"status": "BLOCKED", "filings": []}

    svc._snapshot = {}
    with patch.object(svc, "sec_submissions", return_value={"filings": {}}):
        svc._refresh(("MSFT",))
    assert svc._snapshot["MSFT"] == {"status": "BLOCKED", "filings": []}
    assert svc._refreshing is False


def test_refresh_publishes_each_symbol_independently():
    def fake_fetch(cik, retries=0):
        if cik == svc.CIK_BY_TICKER["NVDA"]:
            raise RuntimeError("timeout")
        return _payload(["10-K"])

    with patch.object(svc, "sec_submissions", side_effect=fake_fetch):
        svc._refresh(("MSFT", "NVDA", "ZZZZ"))
    assert svc._snapshot["MSFT"]["status"] == "LIVE"
    assert svc._snapshot["NVDA"] == {"status": "BLOCKED", "filings": []}
    assert svc._snapshot["ZZZZ"] == {"status": "CIK_UNMAPPED", "filings": []}
    assert svc._refreshing is False


def test_refresh_empty_request_resets_refreshing_flag():
    svc._refreshing = True
    with patch.object(svc, "sec_submissions") as fetch:
        svc._refresh(())
    fetch.assert_not_called()
    assert svc._snapshot == {}
    assert svc._refreshing is False


# --- get_sec_filings --------------------------------------------------------


def test_get_normalizes_dedupes_and_starts_background_refresh():
    with patch.object(svc, "Thread") as thread:
        result = svc.get_sec_filings([" msft ", "MSFT", "", "nvda"])
    assert result["status"] == "REFRESHING"
    assert result["source"] == "SEC EDGAR submissions"
    assert list(result["symbols"]) == ["MSFT", "NVDA"]
    assert result["symbols"]["MSFT"] == {"status": "LOADING", "filings": []}
    thread.assert_called_once_with(
        target=svc._refresh, args=(("MSFT", "NVDA"),),
        name="sec-watchlist-refresh", daemon=True,
    )
    thread.return_value.start.assert_called_once_with()
    assert svc._refreshing is True


def test_get_serves_fresh_snapshot_without_refreshing():
    svc._snapshot = {"MSFT": {"status": "LIVE", "company_name": "Microsoft", "filings": []}}
    svc._built_at = monotonic()
    with patch.object(svc, "Thread") as thread:
        result = svc.get_sec_filings(["MSFT"])
    thread.assert_not_called()
    assert result["status"] == "CACHED"
    assert result["symbols"]["MSFT"]["status"] == "LIVE"


def test_get_refreshes_when_snapshot_is_stale():
    svc._snapshot = {"MSFT": {"status": "LIVE", "company_name": "Microsoft", "filings": []}}
    svc._built_at = monotonic() - svc._CACHE_SECONDS - 1
    with patch.object(svc, "Thread") as thread:
        result = svc.get_sec_filings(["MSFT"])
    thread.assert_called_once()
    assert result["status"] == "REFRESHING"
    # Last-known data is served while the refresh runs; it is not blanked.
    assert result["symbols"]["MSFT"]["status"] == "LIVE"


def test_get_does_not_start_a_second_refresh_while_one_runs():
    svc._refreshing = True
    with patch.object(svc, "Thread") as thread:
        result = svc.get_sec_filings(["MSFT"])
    thread.assert_not_called()
    assert result["symbols"]["MSFT"] == {"status": "LOADING", "filings": []}


def test_get_empty_request_with_fresh_cache_is_cached_and_empty():
    svc._built_at = monotonic()
    with patch.object(svc, "Thread") as thread:
        result = svc.get_sec_filings(["", "  "])
    thread.assert_not_called()
    assert result == {"status": "CACHED", "symbols": {}, "source": "SEC EDGAR submissions"}
