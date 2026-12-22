import unittest
from unittest.mock import patch

from hedge_desk import market_context_service


class MarketContextServiceTests(unittest.TestCase):
    def tearDown(self):
        with market_context_service._lock:
            market_context_service._snapshot = None
            market_context_service._built_at = 0.0
            market_context_service._refreshing = False
            market_context_service._store_checked = False

    def test_first_request_returns_without_waiting_for_provider_fanout(self):
        with patch.object(market_context_service, "Thread") as thread:
            snapshot = market_context_service.get_market_context_snapshot()

        self.assertEqual(snapshot["status"], "LOADING")
        self.assertFalse(snapshot["trade_authorized"])
        thread.assert_called_once()
        thread.return_value.start.assert_called_once()

    def test_last_good_snapshot_is_returned_while_refresh_runs(self):
        saved = {
            "schema_version": "hedge-desk-market-context-1.0.0",
            "status": "DEGRADED",
            "live_sources": 1,
            "blocked_sources": 1,
            "unconfigured_sources": 0,
            "sources": {},
            "trade_authorized": False,
        }
        with market_context_service._lock:
            market_context_service._snapshot = saved
            market_context_service._built_at = 0.0
            market_context_service._refreshing = True

        with patch.object(market_context_service, "Thread") as thread:
            snapshot = market_context_service.get_market_context_snapshot()

        self.assertIs(snapshot, saved)
        self.assertFalse(snapshot["trade_authorized"])
        thread.assert_not_called()

    def test_fresh_snapshot_does_not_queue_a_refresh(self):
        saved = {"status": "LIVE", "trade_authorized": False}
        with market_context_service._lock:
            market_context_service._snapshot = saved
            market_context_service._built_at = 1_000.0
            market_context_service._refreshing = False

        with patch.object(market_context_service, "monotonic", return_value=1_100.0), patch.object(
            market_context_service, "Thread"
        ) as thread:
            snapshot = market_context_service.get_market_context_snapshot()

        self.assertIs(snapshot, saved)
        thread.assert_not_called()

    def test_stale_snapshot_queues_refresh_and_returns_immediately(self):
        saved = {"status": "DEGRADED", "trade_authorized": False}
        with market_context_service._lock:
            market_context_service._snapshot = saved
            market_context_service._built_at = 0.0
            market_context_service._refreshing = False

        with patch.object(
            market_context_service, "monotonic", return_value=10_000.0
        ), patch.object(market_context_service, "Thread") as thread:
            snapshot = market_context_service.get_market_context_snapshot()

        self.assertIs(snapshot, saved)
        thread.assert_called_once()
        thread.return_value.start.assert_called_once()
        self.assertTrue(market_context_service._refreshing)


class MarketContextRefreshTests(unittest.TestCase):
    """Deterministic coverage of _refresh: the fail-closed background path."""

    def setUp(self):
        with market_context_service._lock:
            market_context_service._snapshot = None
            market_context_service._built_at = 0.0
            market_context_service._refreshing = True
            market_context_service._store_checked = False

    def tearDown(self):
        with market_context_service._lock:
            market_context_service._snapshot = None
            market_context_service._built_at = 0.0
            market_context_service._refreshing = False
            market_context_service._store_checked = False

    def _run_refresh(self, *, stored=None, fresh=None, build_error=None, persist_error=None):
        build = patch.object(
            market_context_service,
            "build_market_context",
            side_effect=build_error,
            return_value=fresh,
        )
        load = patch.object(
            market_context_service, "load_latest_market_context", return_value=stored
        )
        persist = patch.object(
            market_context_service,
            "persist_latest_market_context",
            side_effect=persist_error,
            return_value={"status": "PERSISTED"},
        )
        clock = patch.object(market_context_service, "monotonic", return_value=5_000.0)
        with build as build_mock, load as load_mock, persist as persist_mock, clock:
            market_context_service._refresh()
        return build_mock, load_mock, persist_mock

    def test_cold_refresh_publishes_fresh_snapshot_with_safety_stamps(self):
        fresh = {"status": "LIVE", "live_sources": 3, "trade_authorized": True}

        _, _, persist_mock = self._run_refresh(stored=None, fresh=fresh)

        snapshot = market_context_service._snapshot
        self.assertIs(snapshot, fresh)
        self.assertFalse(snapshot["trade_authorized"])
        self.assertTrue(snapshot["generated_at"])
        self.assertEqual(snapshot["storage"], {"status": "PERSISTED"})
        persist_mock.assert_called_once_with(fresh)
        self.assertEqual(market_context_service._built_at, 5_000.0)
        self.assertFalse(market_context_service._refreshing)
        self.assertTrue(market_context_service._store_checked)

    def test_stored_snapshot_is_adopted_before_fresh_build_replaces_it(self):
        stored = {"status": "DEGRADED", "trade_authorized": False}
        seen_during_build = {}

        def build():
            seen_during_build["snapshot"] = market_context_service._snapshot
            return {"status": "LIVE"}

        with patch.object(
            market_context_service, "load_latest_market_context", return_value=stored
        ), patch.object(
            market_context_service, "build_market_context", side_effect=build
        ), patch.object(
            market_context_service,
            "persist_latest_market_context",
            return_value={"status": "PERSISTED"},
        ), patch.object(market_context_service, "monotonic", return_value=5_000.0):
            market_context_service._refresh()

        self.assertIs(seen_during_build["snapshot"], stored)
        self.assertEqual(market_context_service._snapshot["status"], "LIVE")

    def test_store_is_checked_only_once_across_refreshes(self):
        self._run_refresh(stored={"status": "DEGRADED"}, fresh={"status": "LIVE"})
        with market_context_service._lock:
            market_context_service._refreshing = True

        _, load_mock, _ = self._run_refresh(
            stored={"status": "SHOULD_NOT_LOAD"}, fresh={"status": "LIVE"}
        )

        load_mock.assert_not_called()
        self.assertEqual(market_context_service._snapshot["status"], "LIVE")

    def test_non_dict_stored_value_is_ignored(self):
        self._run_refresh(stored="not-a-snapshot", fresh={"status": "LIVE"})

        self.assertEqual(market_context_service._snapshot["status"], "LIVE")
        self.assertFalse(market_context_service._refreshing)

    def test_stored_snapshot_never_replaces_an_existing_last_good(self):
        last_good = {"status": "DEGRADED", "trade_authorized": False}
        with market_context_service._lock:
            market_context_service._snapshot = last_good

        self._run_refresh(
            stored={"status": "STALE_STORE"},
            build_error=RuntimeError("provider fan-out failed"),
        )

        self.assertIs(market_context_service._snapshot, last_good)
        self.assertFalse(market_context_service._refreshing)

    def test_failed_refresh_with_no_snapshot_fails_closed_to_blocked(self):
        self._run_refresh(build_error=RuntimeError("provider fan-out failed"))

        snapshot = market_context_service._snapshot
        self.assertEqual(snapshot["status"], "BLOCKED")
        self.assertEqual(snapshot["reason_code"], "MARKET_CONTEXT_REFRESH_FAILED")
        self.assertEqual(snapshot["storage"], {"status": "UNAVAILABLE"})
        self.assertFalse(snapshot["trade_authorized"])
        self.assertEqual(snapshot["live_sources"], 0)
        # built_at is stamped, so the next retry waits out the refresh window
        # instead of hammering the providers on every request.
        self.assertEqual(market_context_service._built_at, 5_000.0)
        self.assertFalse(market_context_service._refreshing)

    def test_failed_refresh_keeps_last_good_snapshot_untouched(self):
        last_good = {"status": "DEGRADED", "generated_at": "earlier", "trade_authorized": False}
        with market_context_service._lock:
            market_context_service._snapshot = last_good
            market_context_service._built_at = 123.0
            market_context_service._store_checked = True

        self._run_refresh(build_error=RuntimeError("provider fan-out failed"))

        self.assertIs(market_context_service._snapshot, last_good)
        self.assertEqual(market_context_service._built_at, 123.0)
        self.assertFalse(market_context_service._refreshing)

    def test_persist_failure_discards_the_fresh_snapshot(self):
        self._run_refresh(
            fresh={"status": "LIVE"}, persist_error=OSError("store unavailable")
        )

        snapshot = market_context_service._snapshot
        self.assertEqual(snapshot["status"], "BLOCKED")
        self.assertEqual(snapshot["reason_code"], "MARKET_CONTEXT_REFRESH_FAILED")
        self.assertFalse(market_context_service._refreshing)


if __name__ == "__main__":
    unittest.main()
