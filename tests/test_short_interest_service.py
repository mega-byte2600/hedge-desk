"""Deterministic tests for the FINRA short-interest cache service (Desk 5).

The service is fail-closed: no credential -> UNCONFIGURED, a failed token or
per-symbol fetch -> BLOCKED, no matching settlement report ->
NO_MATCHING_REPORT. It must never invent a short-interest number. All network
and threading seams are patched; no live FINRA call is made.
"""

from types import SimpleNamespace
from unittest.mock import patch

import pytest

from hedge_desk import short_interest_service as svc


@pytest.fixture(autouse=True)
def reset_service_state(monkeypatch):
    monkeypatch.delenv("FINRA_CLIENT_ID", raising=False)
    monkeypatch.delenv("FINRA_CLIENT_SECRET", raising=False)
    svc._snapshot = {}
    svc._built_at = 0.0
    svc._refreshing = False
    yield
    svc._snapshot = {}
    svc._built_at = 0.0
    svc._refreshing = False


def _configure(monkeypatch):
    monkeypatch.setenv("FINRA_CLIENT_ID", "test-id")
    monkeypatch.setenv("FINRA_CLIENT_SECRET", "test-secret")


def _row(symbol, settlement, current):
    return {
        "symbolCode": symbol,
        "settlementDate": settlement,
        "issueName": f"{symbol} Inc",
        "currentShortPositionQuantity": current,
        "previousShortPositionQuantity": current - 10,
        "changePercent": 1.5,
        "averageDailyVolumeQuantity": 1000,
        "daysToCoverQuantity": 2.5,
        "marketClassCode": "NNM",
        "revisionFlag": "N",
    }


def test_unconfigured_normalizes_and_dedupes_symbols():
    result = svc.get_short_interest([" aapl ", "AAPL", "", "msft"])
    assert result["status"] == "UNCONFIGURED"
    assert list(result["symbols"]) == ["AAPL", "MSFT"]
    assert result["symbols"]["AAPL"] == {"status": "UNCONFIGURED"}
    assert result["source"] == svc.SOURCE
    # The interpretation guardrail must stay attached to every payload.
    assert "twice-monthly" in result["interpretation"]
    assert "not daily short-sale volume" in result["interpretation"]


def test_partially_configured_credentials_stay_unconfigured(monkeypatch):
    monkeypatch.setenv("FINRA_CLIENT_ID", "test-id")
    result = svc.get_short_interest(["AAPL"])
    assert result["status"] == "UNCONFIGURED"
    assert result["symbols"] == {"AAPL": {"status": "UNCONFIGURED"}}


def test_refresh_picks_latest_matching_settlement_and_maps_fields():
    rows = [
        _row("AAPL", "2026-11-14", 900),
        _row("MSFT", "2026-11-28", 5000),  # other symbol: ignored
        _row("aapl", "2026-11-28", 1234),  # latest match, case-insensitive
    ]
    with patch.object(svc, "_finra_oauth_token", return_value="tok"), patch.object(
        svc, "finra_equity", return_value=SimpleNamespace(rows=rows)
    ) as fetch:
        svc._refresh(("AAPL",))
    fetch.assert_called_once_with(
        "consolidated_short_interest",
        limit=3,
        access_token="tok",
        symbol_code="AAPL",
    )
    entry = svc._snapshot["AAPL"]
    assert entry["status"] == "LIVE"
    assert entry["settlement_date"] == "2026-11-28"
    assert entry["current_short_position"] == 1234
    assert entry["previous_short_position"] == 1224
    assert entry["days_to_cover"] == 2.5
    assert entry["source"] == svc.SOURCE
    assert svc._refreshing is False
    assert svc._built_at > 0


def test_refresh_without_matching_report_fails_closed():
    with patch.object(svc, "_finra_oauth_token", return_value="tok"), patch.object(
        svc, "finra_equity", return_value=SimpleNamespace(rows=[_row("MSFT", "2026-11-28", 1)])
    ):
        svc._refresh(("AAPL",))
    assert svc._snapshot["AAPL"] == {"status": "NO_MATCHING_REPORT"}


def test_refresh_per_symbol_failure_is_blocked_not_fatal():
    def fetch(dataset, limit, access_token, symbol_code):
        if symbol_code == "BAD":
            raise RuntimeError("finra 500")
        return SimpleNamespace(rows=[_row(symbol_code, "2026-11-28", 42)])

    with patch.object(svc, "_finra_oauth_token", return_value="tok"), patch.object(
        svc, "finra_equity", side_effect=fetch
    ):
        svc._refresh(("BAD", "AAPL"))
    assert svc._snapshot["BAD"] == {"status": "BLOCKED"}
    assert svc._snapshot["AAPL"]["status"] == "LIVE"
    assert svc._refreshing is False


def test_refresh_token_failure_blocks_every_symbol():
    svc._refreshing = True
    with patch.object(svc, "_finra_oauth_token", side_effect=RuntimeError("oauth down")):
        svc._refresh(("AAPL", "MSFT"))
    assert svc._snapshot == {
        "AAPL": {"status": "BLOCKED"},
        "MSFT": {"status": "BLOCKED"},
    }
    assert svc._refreshing is False


def test_cached_live_snapshot_served_without_refresh(monkeypatch):
    _configure(monkeypatch)
    svc._snapshot = {"AAPL": {"status": "LIVE", "current_short_position": 7}}
    svc._built_at = svc.monotonic()
    with patch.object(svc, "Thread") as thread:
        result = svc.get_short_interest(["aapl"])
    thread.assert_not_called()
    assert result["status"] == "LIVE"
    assert result["symbols"]["AAPL"]["current_short_position"] == 7


def test_missing_symbol_starts_background_refresh(monkeypatch):
    _configure(monkeypatch)
    started = {}

    class FakeThread:
        def __init__(self, target, args, name, daemon):
            started.update(target=target, args=args, name=name, daemon=daemon)

        def start(self):
            started["started"] = True

    with patch.object(svc, "Thread", FakeThread):
        result = svc.get_short_interest(["aapl", "AAPL"])
    assert result["status"] == "REFRESHING"
    assert result["symbols"] == {"AAPL": {"status": "LOADING"}}
    assert started["args"] == (("AAPL",),)
    assert started["daemon"] is True
    assert started["started"] is True
    assert svc._refreshing is True


def test_stale_snapshot_triggers_refresh(monkeypatch):
    _configure(monkeypatch)
    svc._snapshot = {"AAPL": {"status": "LIVE"}}
    svc._built_at = svc.monotonic() - svc._cache_seconds - 1
    with patch.object(svc, "Thread") as thread:
        result = svc.get_short_interest(["AAPL"])
    thread.assert_called_once()
    assert result["status"] == "REFRESHING"
    # Last-known row is still served while the refresh runs.
    assert result["symbols"]["AAPL"] == {"status": "LIVE"}


@pytest.mark.parametrize(
    "rows,expected",
    [
        ({"AAPL": {"status": "NO_MATCHING_REPORT"}}, "NO_MATCHING_REPORT"),
        (
            {
                "AAPL": {"status": "NO_MATCHING_REPORT"},
                "MSFT": {"status": "BLOCKED"},
            },
            "PARTIAL",
        ),
        ({"AAPL": {"status": "BLOCKED"}}, "BLOCKED"),
    ],
)
def test_cached_status_aggregation(monkeypatch, rows, expected):
    _configure(monkeypatch)
    svc._snapshot = dict(rows)
    svc._built_at = svc.monotonic()
    with patch.object(svc, "Thread") as thread:
        result = svc.get_short_interest(list(rows))
    thread.assert_not_called()
    assert result["status"] == expected
