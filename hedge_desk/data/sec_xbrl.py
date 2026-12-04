"""SEC XBRL company facts for Desk 5 forensic signals (ADR-0010, item D1). New adapter.

Onboarded with ``/carpedata onboard`` (2026-12-04). It does NOT change the established
``open_market_feeds.sec_companyfacts`` client, which stays exactly as it is.

Why a separate adapter: Desk 5 needs a stricter contract than the established client.
* **403 and 429 stop the call** and are reported (``FORBIDDEN`` / ``RATE_LIMITED``). They are
  never retried and never routed around (CarpeDATA invariant 4; SEC fair-access policy).
* Transport errors and 5xx get at most ``max_attempts`` (default 2) with backoff and jitter.
* **At most 10 requests per second** across the process (SEC fair-access limit), enforced by a
  rate limiter with an injected clock.
* **Schema validation** of the company-facts payload; malformed rows are dropped and counted,
  never repaired or invented.
* **Last-known-good cache** with an as-of stamp. On failure the last REAL payload is served
  labelled ``STALE`` with its age and the live error; with no cache it fails closed.
* **Point-in-time** reads: ``concept_series(..., as_of)`` returns only facts filed on or before
  ``as_of`` and flags restatements.

The transport is injected; tests are hermetic. The declared User-Agent comes from the existing
``feed_base._sec_transport`` (identity rules unchanged). Ships dark: no caller uses it until the
GP enables Desk 5's forensic signals (F1).
"""
from __future__ import annotations

import json
import math
import os
import random
import re
import threading
import time
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Callable, Dict, List, Mapping, Optional, Tuple

from hedge_desk.data.feed_base import Transport, _sec_transport

PROVIDER_ID = "sec-xbrl-desk5"
ADAPTER_VERSION = "1.0.0"
URL = "https://data.sec.gov/api/xbrl/companyfacts/CIK{cik}.json"
MAX_REQUESTS_PER_SECOND = 10
REQUIRED_ROW_FIELDS = ("end", "val", "accn", "form", "filed")
_DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")


class RateLimiter:
    """Minimum spacing between requests (thread-safe). Clock and sleep are injectable."""

    def __init__(self, per_second: int = MAX_REQUESTS_PER_SECOND,
                 clock: Callable[[], float] = time.monotonic,
                 sleep: Callable[[float], None] = time.sleep) -> None:
        self.interval = 1.0 / per_second
        self.clock, self.sleep = clock, sleep
        self._next = 0.0
        self._lock = threading.Lock()

    def wait(self) -> None:
        with self._lock:
            now = self.clock()
            if now < self._next:
                self.sleep(self._next - now)
                now = self._next
            self._next = now + self.interval


_LIMITER = RateLimiter()


@dataclass(frozen=True)
class Fact:
    taxonomy: str
    concept: str
    unit: str
    start: Optional[str]
    end: str
    val: float
    accn: str
    form: str
    fy: Optional[int]
    fp: Optional[str]
    filed: str
    restated: bool = False       # an earlier filing (on or before as_of) reported a different value


@dataclass(frozen=True)
class XbrlResult:
    status: str                  # LIVE | STALE | BLOCKED
    reason: str                  # OK | FORBIDDEN | RATE_LIMITED | TRANSPORT_FAILED |
    #                              PAYLOAD_MALFORMED | EMPTY_PAYLOAD | CIK_INVALID
    cik: Optional[str]
    entity: Optional[str] = None
    fetched_at: Optional[str] = None     # when the served payload was fetched (UTC ISO)
    age_seconds: Optional[float] = None  # age of the served payload at read time
    live_error: Optional[str] = None     # the live failure, when STALE or BLOCKED
    dropped_rows: int = 0
    attempts: int = 0
    payload: Optional[Mapping] = field(default=None, repr=False)
    trade_authorized: bool = False
    provider: str = PROVIDER_ID


def normalize_cik(cik) -> Optional[str]:
    s = str(cik).strip()
    if isinstance(cik, bool) or not s.isdigit() or len(s) > 10 or int(s) == 0:
        return None
    return s.zfill(10)


def validate(payload) -> Tuple[Optional[Dict], int, str]:
    """Return (clean payload, dropped row count, reason). Never repairs a value."""
    if not isinstance(payload, dict) or not isinstance(payload.get("facts"), dict):
        return None, 0, "PAYLOAD_MALFORMED"
    if "cik" not in payload or not isinstance(payload.get("entityName"), str):
        return None, 0, "PAYLOAD_MALFORMED"
    dropped = 0
    clean: Dict[str, Dict] = {}
    for tax, concepts in payload["facts"].items():
        if not isinstance(concepts, dict):
            return None, 0, "PAYLOAD_MALFORMED"
        for concept, body in concepts.items():
            units = body.get("units") if isinstance(body, dict) else None
            if not isinstance(units, dict):
                dropped += 1
                continue
            for unit, rows in units.items():
                if not isinstance(rows, list):
                    dropped += 1
                    continue
                good = []
                for row in rows:
                    ok = (isinstance(row, dict) and all(k in row for k in REQUIRED_ROW_FIELDS)
                          and isinstance(row["val"], (int, float))
                          and not isinstance(row["val"], bool) and math.isfinite(row["val"])
                          and all(isinstance(row[k], str) and _DATE.match(row[k])
                                  for k in ("end", "filed"))
                          and (row.get("start") is None
                               or (isinstance(row["start"], str) and _DATE.match(row["start"]))))
                    if ok:
                        good.append(row)
                    else:
                        dropped += 1
                if good:
                    clean.setdefault(tax, {}).setdefault(concept, {"units": {}})["units"][unit] = good
    if not clean:
        return None, dropped, "EMPTY_PAYLOAD"
    out = dict(payload)
    out["facts"] = clean
    return out, dropped, "OK"


def _utc(now: Callable[[], datetime]) -> datetime:
    return now().astimezone(timezone.utc)


def _cache_path(cache_dir: str, cik10: str) -> str:
    return os.path.join(cache_dir, f"CIK{cik10}.json")


def _read_cache(cache_dir: Optional[str], cik10: str):
    if not cache_dir:
        return None
    try:
        with open(_cache_path(cache_dir, cik10), "r", encoding="utf-8") as fh:
            doc = json.load(fh)
        clean, dropped, reason = validate(doc.get("payload"))
        if reason != "OK" or not isinstance(doc.get("fetched_at"), str):
            return None
        return clean, dropped, doc["fetched_at"]
    except (OSError, ValueError, AttributeError):
        return None


def _write_cache(cache_dir: Optional[str], cik10: str, payload: Mapping, fetched_at: str) -> None:
    if not cache_dir:
        return
    os.makedirs(cache_dir, exist_ok=True)
    tmp = _cache_path(cache_dir, cik10) + ".tmp"
    with open(tmp, "w", encoding="utf-8") as fh:
        json.dump({"fetched_at": fetched_at, "provider": PROVIDER_ID, "payload": payload}, fh)
    os.replace(tmp, _cache_path(cache_dir, cik10))


def fetch_companyfacts(cik, transport: Transport = _sec_transport,
                       cache_dir: Optional[str] = None,
                       now: Callable[[], datetime] = lambda: datetime.now(timezone.utc),
                       limiter: RateLimiter = _LIMITER, max_attempts: int = 2,
                       sleep: Callable[[float], None] = time.sleep,
                       rng: Optional[random.Random] = None) -> XbrlResult:
    """Fetch one issuer's company facts under the Desk 5 contract (see module docstring)."""
    cik10 = normalize_cik(cik)
    if cik10 is None:
        return XbrlResult("BLOCKED", "CIK_INVALID", None, live_error="CIK must be 1-10 digits")
    rng = rng or random.Random()
    reason, error, attempts = "TRANSPORT_FAILED", "", 0
    for attempt in range(1, max(1, max_attempts) + 1):
        attempts = attempt
        limiter.wait()
        try:
            status, raw = transport(URL.format(cik=cik10))
        except Exception as exc:                      # network error: transient
            status, raw = 0, b""
            error = f"transport error: {type(exc).__name__}"
        if status == 200:
            try:
                payload = json.loads(raw.decode("utf-8")) if raw else None
            except (ValueError, UnicodeDecodeError):
                payload = None
            clean, dropped, reason = validate(payload)
            if reason == "OK":
                fetched = _utc(now).isoformat()
                _write_cache(cache_dir, cik10, clean, fetched)
                return XbrlResult("LIVE", "OK", cik10, clean.get("entityName"), fetched, 0.0,
                                  None, dropped, attempts, clean)
            error = f"HTTP 200 but {reason}"
            break                                     # schema drift is not transient
        if status in (403, 429):                      # stop: never retried, never routed around
            reason = "FORBIDDEN" if status == 403 else "RATE_LIMITED"
            error = f"HTTP {status}"
            break
        if status and not (500 <= status < 600):
            reason, error = "TRANSPORT_FAILED", f"HTTP {status}"
            break
        reason = "TRANSPORT_FAILED"
        error = error or f"HTTP {status or 'no response'}"
        if attempt < max_attempts:
            sleep(0.5 * 2 ** (attempt - 1) + rng.uniform(0, 0.25))   # backoff + jitter
    cached = _read_cache(cache_dir, cik10)
    if cached is not None:
        clean, dropped, fetched = cached
        try:
            age = (_utc(now) - datetime.fromisoformat(fetched)).total_seconds()
        except ValueError:
            age = None
        return XbrlResult("STALE", reason, cik10, clean.get("entityName"), fetched, age, error,
                          dropped, attempts, clean)
    return XbrlResult("BLOCKED", reason, cik10, live_error=error, attempts=attempts)


def concept_series(result: XbrlResult, taxonomy: str, concept: str, unit: str,
                   as_of: str) -> Tuple[Fact, ...]:
    """Point-in-time facts: filed on or before ``as_of``; one row per period, latest filing wins.

    A row is flagged ``restated`` when an earlier filing (also on or before ``as_of``) reported a
    different value for the same period. Returns () if the concept or unit is absent.
    """
    if not _DATE.match(as_of or ""):
        raise ValueError("as_of must be YYYY-MM-DD")
    if result.payload is None:
        return ()
    rows = (result.payload["facts"].get(taxonomy, {}).get(concept, {})
            .get("units", {}).get(unit, []))
    by_period: Dict[Tuple[Optional[str], str], List[dict]] = {}
    for row in rows:
        if row["filed"] <= as_of:
            by_period.setdefault((row.get("start"), row["end"]), []).append(row)
    out = []
    for (start, end), group in by_period.items():
        group.sort(key=lambda r: (r["filed"], r["accn"]))
        last = group[-1]
        restated = any(r["val"] != last["val"] for r in group[:-1])
        out.append(Fact(taxonomy, concept, unit, start, end, float(last["val"]), last["accn"],
                        last["form"], last.get("fy"), last.get("fp"), last["filed"], restated))
    out.sort(key=lambda f: (f.end, f.start or ""))
    return tuple(out)


__all__ = ["ADAPTER_VERSION", "Fact", "PROVIDER_ID", "RateLimiter", "XbrlResult",
           "concept_series", "fetch_companyfacts", "normalize_cik", "validate"]
