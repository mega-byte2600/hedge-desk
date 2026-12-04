"""D1 (ADR-0010): the Desk 5 SEC XBRL company-facts adapter, hermetic.

Every case injects a fake transport; nothing touches the network. The fixture below is a
SYNTHETIC payload in the published company-facts JSON shape (test-only, SOUL rule 1); its
numbers are not any issuer's real figures. Real dated filings are F1's fixtures.
"""
import json
import random
import tempfile
import unittest
from datetime import datetime, timedelta, timezone

from hedge_desk.data import sec_xbrl as X

T0 = datetime(2026, 12, 4, 12, 0, tzinfo=timezone.utc)


def fixture():
    return {
        "cik": 1234567, "entityName": "Synthetic Fixture Corp",
        "facts": {"us-gaap": {
            "Revenues": {"units": {"USD": [
                {"start": "2025-01-01", "end": "2025-12-31", "val": 1000, "accn": "0000000000-26-000001",
                 "fy": 2025, "fp": "FY", "form": "10-K", "filed": "2026-02-15"},
                # The same period restated in a later filing.
                {"start": "2025-01-01", "end": "2025-12-31", "val": 950, "accn": "0000000000-26-000009",
                 "fy": 2026, "fp": "FY", "form": "10-K/A", "filed": "2026-06-01"},
                {"start": "2026-01-01", "end": "2026-03-31", "val": 300, "accn": "0000000000-26-000004",
                 "fy": 2026, "fp": "Q1", "form": "10-Q", "filed": "2026-05-01"},
                {"end": "2026-03-31", "val": "bad", "accn": "x", "form": "10-Q", "filed": "2026-05-01"},
            ]}},
            "Broken": {"label": "no units"},
        }},
    }


class FakeTransport:
    def __init__(self, *responses):
        self.responses = list(responses)
        self.urls = []

    def __call__(self, url):
        self.urls.append(url)
        r = self.responses.pop(0)
        if isinstance(r, Exception):
            raise r
        return r


class NoWait:
    def wait(self):
        pass


def ok(payload=None):
    return 200, json.dumps(payload or fixture()).encode()


def fetch(transport, **kw):
    kw.setdefault("limiter", NoWait())
    kw.setdefault("sleep", lambda s: None)
    kw.setdefault("now", lambda: T0)
    kw.setdefault("rng", random.Random(0))
    return X.fetch_companyfacts("1234567", transport, **kw)


class Live(unittest.TestCase):
    def test_200_is_live_validated_and_dropped_rows_counted(self):
        t = FakeTransport(ok())
        r = fetch(t)
        self.assertEqual((r.status, r.reason, r.cik), ("LIVE", "OK", "0001234567"))
        self.assertEqual(t.urls, ["https://data.sec.gov/api/xbrl/companyfacts/CIK0001234567.json"])
        self.assertEqual(r.dropped_rows, 2)                  # the bad row + the unit-less concept
        self.assertFalse(r.trade_authorized)
        self.assertEqual(r.fetched_at, T0.isoformat())


class StopCodes(unittest.TestCase):
    def test_403_and_429_stop_after_one_attempt(self):
        for code, reason in ((403, "FORBIDDEN"), (429, "RATE_LIMITED")):
            t = FakeTransport((code, b"denied"), ok())
            r = fetch(t, max_attempts=5)
            self.assertEqual((r.status, r.reason, r.attempts), ("BLOCKED", reason, 1))
            self.assertEqual(len(t.urls), 1, "403/429 must never be retried")

    def test_5xx_and_network_errors_retry_with_bounded_backoff(self):
        sleeps = []
        t = FakeTransport((503, b""), OSError("reset"), ok())
        r = fetch(t, max_attempts=3, sleep=sleeps.append)
        self.assertEqual((r.status, r.attempts), ("LIVE", 3))
        self.assertEqual(len(sleeps), 2)
        self.assertTrue(0.5 <= sleeps[0] <= 0.75 and 1.0 <= sleeps[1] <= 1.25, sleeps)

    def test_5xx_exhausts_attempts_then_fails_closed(self):
        t = FakeTransport((500, b""), (502, b""))
        r = fetch(t)
        self.assertEqual((r.status, r.reason, r.attempts), ("BLOCKED", "TRANSPORT_FAILED", 2))
        self.assertIsNone(r.payload)

    def test_404_is_not_retried(self):
        t = FakeTransport((404, b""), ok())
        self.assertEqual(fetch(t).attempts, 1)


class SchemaDrift(unittest.TestCase):
    def test_malformed_and_empty_payloads_fail_closed_without_retry(self):
        cases = [((200, b"not json"), "PAYLOAD_MALFORMED"),
                 (ok({"cik": 1, "entityName": "X", "facts": []}), "PAYLOAD_MALFORMED"),
                 (ok({"cik": 1, "facts": {}}), "PAYLOAD_MALFORMED"),
                 (ok({"cik": 1, "entityName": "X", "facts": {"us-gaap": {}}}), "EMPTY_PAYLOAD"),
                 ((200, b""), "PAYLOAD_MALFORMED")]
        for resp, reason in cases:
            t = FakeTransport(resp, ok())
            r = fetch(t)
            self.assertEqual((r.status, r.reason, len(t.urls)), ("BLOCKED", reason, 1), resp)

    def test_values_are_never_repaired(self):
        bad = fixture()
        rows = bad["facts"]["us-gaap"]["Revenues"]["units"]["USD"]
        rows.append(dict(rows[0], val=float("inf")))
        rows.append(dict(rows[0], val=True))
        rows.append(dict(rows[0], filed="2026/02/15"))
        clean, dropped, reason = X.validate(bad)
        self.assertEqual(reason, "OK")
        self.assertEqual(dropped, 5)
        self.assertEqual(len(clean["facts"]["us-gaap"]["Revenues"]["units"]["USD"]), 3)

    def test_invalid_cik_makes_no_call(self):
        t = FakeTransport()
        for bad in ("abc", "", "0", "12345678901", True, -5):
            r = X.fetch_companyfacts(bad, t, limiter=NoWait())
            self.assertEqual(r.reason, "CIK_INVALID")
        self.assertEqual(t.urls, [])


class StaleFallback(unittest.TestCase):
    def test_last_real_payload_served_stale_with_age_and_live_error(self):
        with tempfile.TemporaryDirectory() as d:
            self.assertEqual(fetch(FakeTransport(ok()), cache_dir=d).status, "LIVE")
            later = T0 + timedelta(hours=30)
            r = fetch(FakeTransport((429, b"")), cache_dir=d, now=lambda: later)
            self.assertEqual((r.status, r.reason), ("STALE", "RATE_LIMITED"))
            self.assertEqual(r.age_seconds, 30 * 3600)
            self.assertEqual(r.live_error, "HTTP 429")
            self.assertEqual(r.fetched_at, T0.isoformat())
            self.assertIsNotNone(r.payload)
            self.assertFalse(r.trade_authorized)

    def test_corrupt_cache_is_ignored_not_trusted(self):
        with tempfile.TemporaryDirectory() as d:
            with open(f"{d}/CIK0001234567.json", "w") as fh:
                fh.write('{"fetched_at": "2026-01-01T00:00:00+00:00", "payload": {"facts": 1}}')
            r = fetch(FakeTransport((503, b""), (503, b"")), cache_dir=d)
            self.assertEqual(r.status, "BLOCKED")

    def test_no_cache_fails_closed(self):
        r = fetch(FakeTransport((503, b""), (503, b"")))
        self.assertEqual(r.status, "BLOCKED")
        self.assertIsNone(r.payload)


class RateLimit(unittest.TestCase):
    def test_at_most_ten_requests_per_second(self):
        clock = [0.0]
        slept = []

        def sleep(s):
            slept.append(s)
            clock[0] += s

        lim = X.RateLimiter(10, clock=lambda: clock[0], sleep=sleep)
        stamps = []
        for _ in range(25):
            lim.wait()
            stamps.append(clock[0])
        gaps = [b - a for a, b in zip(stamps, stamps[1:])]
        self.assertTrue(all(g >= 0.1 - 1e-12 for g in gaps))
        # Any 11 consecutive requests span at least one second (rolling window, float tolerance).
        self.assertTrue(all(stamps[i + 10] - stamps[i] >= 1.0 - 1e-9
                            for i in range(len(stamps) - 10)))
        self.assertTrue(slept)

    def test_every_attempt_waits_on_the_limiter(self):
        class Count:
            n = 0

            def wait(self):
                Count.n += 1
        fetch(FakeTransport((503, b""), ok()), limiter=Count())
        self.assertEqual(Count.n, 2)


class PointInTime(unittest.TestCase):
    def setUp(self):
        self.r = fetch(FakeTransport(ok()))

    def test_only_filings_on_or_before_as_of(self):
        s = X.concept_series(self.r, "us-gaap", "Revenues", "USD", "2026-03-01")
        self.assertEqual([(f.end, f.val, f.restated) for f in s], [("2025-12-31", 1000.0, False)])

    def test_restatement_latest_value_and_flag(self):
        s = X.concept_series(self.r, "us-gaap", "Revenues", "USD", "2026-12-01")
        fy = [f for f in s if f.end == "2025-12-31"][0]
        self.assertEqual((fy.val, fy.form, fy.restated), (950.0, "10-K/A", True))
        self.assertEqual(fy.accn, "0000000000-26-000009")
        self.assertEqual([f.end for f in s], ["2025-12-31", "2026-03-31"])

    def test_absent_concept_and_bad_as_of(self):
        self.assertEqual(X.concept_series(self.r, "us-gaap", "Nope", "USD", "2026-12-01"), ())
        with self.assertRaises(ValueError):
            X.concept_series(self.r, "us-gaap", "Revenues", "USD", "Dec 2026")
        self.assertEqual(X.concept_series(fetch(FakeTransport((500, b""), (500, b""))),
                                          "us-gaap", "Revenues", "USD", "2026-12-01"), ())


if __name__ == "__main__":
    unittest.main()
