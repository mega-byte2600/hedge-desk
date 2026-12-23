"""Real end-of-day equities ingestion from Yahoo Finance's public chart API.

This is the first increment of the true-MVP re-scope (docs/MVP_RESCOPE_2026.md):
an EOD batch pull that is NOT synthetic. It fetches daily closes for a
watchlist at end of day (or any point after a trading day), validates the raw
payload is non-empty, point-in-time-consistent, and dollar/value-parseable, then
hashes it into a ``DataArtifact`` and a deterministic ``BatchManifest`` using the
existing immutable data contracts.

Source and licensing posture (matches docs/architecture/DATA_SOURCE_ARCHITECTURE.md
Tier-0 free/open stack):
- Public non-authenticated quote endpoint returning delayed daily OHLCV. This is
  discovery-grade reference data for research, not a licensed execution feed.
- Only normalized low-frequency fields (date, open, high, low, close, volume)
  are retained as artifacts. No redistribution claim is made; ``redistribution_allowed``
  is False.
- Fail closed: a missing, empty, or malformed payload for any symbol produces a
  QUARANTINE/REJECT row in the batch and never an invented quote.

This module places NO order and computes NO probability or Risk of Ruin. It
validates provenance (the provenance gate's job) and then stops at the immutable
artifact boundary. It does not estimate market value or make a trade decision.
"""

from __future__ import annotations

import json
from decimal import ROUND_HALF_EVEN, Decimal
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from hashlib import sha256
import urllib.error
import urllib.request
from typing import Callable, Dict, Sequence, Tuple

from hedge_desk.data.batch import (
    SourceBatchResult,
    SourceBatchStatus,
    build_batch_manifest,
)
from hedge_desk.data.contracts import DataArtifact

EOD_INGEST_VERSION = "hedge-desk-eod-ingest-1.0.0"
EOD_SOURCE_ID = "yahoo-public-chart-v8"
YAHOO_CHART_URL = "https://query1.finance.yahoo.com/v8/finance/chart/{symbol}?range={range_param}&interval=1d"
DEFAULT_YAHOO_RANGE = "5d"   # lightweight daily batch
FEATURE_YAHOO_RANGE = "3mo"  # enough history for 1/5/21-day + realized-vol features

# Stooq fallback (handoff 2026-09-26: data-source redundancy). Free EOD CSV,
# no API key. Used only when Yahoo fails — same OHLCV schema, honest source
# attribution in the result. Symbol format: {ticker}.us, dates YYYYMMDD.
STOOQ_SOURCE_ID = "stooq-public-csv"
STOOQ_CSV_URL = "https://stooq.com/q/d/l/?s={symbol}.us&d1={d1}&d2={d2}&i=d"

# Transport injection for deterministic tests.
Transport = Callable[[str], Tuple[int, bytes]]


from hedge_desk.data.feed_base import with_retries  # noqa: E402

@dataclass(frozen=True)
class EodDay:
    date: str  # ISO date of the trading day
    close: str  # decimal string close
    open: str
    high: str
    low: str
    volume: int


@dataclass(frozen=True)
class EodSymbolResult:
    symbol: str
    status: SourceBatchStatus
    reason_codes: Tuple[str, ...]
    days: Tuple[EodDay, ...]
    artifact_sha256: str
    source_as_of: datetime
    received_at: datetime
    source_id: str = EOD_SOURCE_ID  # which source actually served this symbol
    dropped_null_days: int = 0  # incomplete Yahoo bars dropped, never invented


PRICE_QUANTUM = Decimal("0.0001")


def _px(value) -> str:
    """Quantize a vendor float price to 4 dp.

    Yahoo's chart API serializes float32 artefacts (12.92 -> 12.920000076293945);
    US equity prices are quoted to at most 4 decimals (Reg NMS Rule 612 sub-penny
    for < $1), so 4 dp is lossless for real quotes and strips the noise.
    """
    q = Decimal(repr(float(value))).quantize(PRICE_QUANTUM, rounding=ROUND_HALF_EVEN)
    return format(q.normalize(), "f") if q != q.to_integral_value() else format(q.to_integral_value(), "f") + ".0"


def _single_attempt_transport(url: str) -> Tuple[int, bytes]:
    req = urllib.request.Request(
        url, headers={"Accept": "application/json", "User-Agent": "hedge-desk/1.0"}
    )
    try:
        with urllib.request.urlopen(req, timeout=25) as resp:
            return resp.status, resp.read()
    except urllib.error.HTTPError as exc:
        return exc.code, exc.read()
    except Exception as exc:
        return 0, str(exc).encode("utf-8")


# Bounded retry with jittered backoff on transient failures (feed_base).
_default_transport = with_retries(_single_attempt_transport)


def _canonical_payload(symbol: str, days: Sequence[EodDay]) -> str:
    """Deterministic, sorted JSON text used as the artifact content hash."""
    rows = sorted(
        (
            {
                "date": day.date,
                "open": day.open,
                "high": day.high,
                "low": day.low,
                "close": day.close,
                "volume": day.volume,
            }
            for day in days
        ),
        key=lambda row: row["date"],
    )
    body = {
        "schema_version": f"{EOD_INGEST_VERSION}",
        "source_id": EOD_SOURCE_ID,
        "symbol": symbol,
        "days": rows,
    }
    return json.dumps(body, sort_keys=True, separators=(",", ":"))


def _decimal_ok(value: str) -> bool:
    if not isinstance(value, str) or not value:
        return False
    try:
        parsed = float(value)
        return parsed == parsed  # NaN check
    except ValueError:
        return False


def _parse_chart_payload(symbol: str, raw: bytes) -> Tuple[Tuple[EodDay, ...], str, int]:
    """Parse Yahoo v8 chart JSON into EodDay rows, a reason code, dropped count.

    Incomplete bars (null OHLC or volume) are DROPPED and counted, not fatal
    — same rule as vix_regime._parse_vix_chart. Yahoo emits a null bar for a
    missing session (observed 2026-12-22, every symbol, 5d and 3mo ranges);
    rejecting the whole series over it quarantined the entire nightly batch
    and would keep doing so while the null sits in the 3mo feature window.
    The freshness gate still sees the real last valid day, so a stale tail
    fails closed honestly. Zero valid bars still fails (NO_VALID_DAYS).
    """
    try:
        data = json.loads(raw.decode("utf-8"))
        result = data["chart"]["result"][0]
        timestamps = result.get("timestamp") or []
        quote = result["indicators"]["quote"][0]
    except (KeyError, IndexError, TypeError, ValueError, UnicodeDecodeError):
        return (), "PAYLOAD_MALFORMED", 0
    meta = result.get("meta") or {}
    symbol_from_meta = meta.get("symbol", "")
    if symbol_from_meta and symbol_from_meta.upper() != symbol.upper():
        return (), "SYMBOL_MISMATCH", 0
    if not isinstance(timestamps, list) or not timestamps:
        return (), "EMPTY_PAYLOAD", 0
    closes = quote.get("close") or []
    opens = quote.get("open") or []
    highs = quote.get("high") or []
    lows = quote.get("low") or []
    volumes = quote.get("volume") or []
    if not (len(closes) == len(timestamps) == len(opens) == len(highs) == len(lows) == len(volumes)):
        return (), "SERIES_LENGTH_MISMATCH", 0
    rows = []
    dropped = 0
    for ts, close, open_, high, low, volume in zip(
        timestamps, closes, opens, highs, lows, volumes
    ):
        if close is None or open_ is None or high is None or low is None or volume is None:
            dropped += 1
            continue
        day_date = datetime.fromtimestamp(int(ts), tz=timezone.utc).date().isoformat()
        vals = {
            "date": day_date,
            "open": _px(open_),
            "high": _px(high),
            "low": _px(low),
            "close": _px(close),
        }
        if not all(_decimal_ok(v) for v in (vals["open"], vals["high"], vals["low"], vals["close"])):
            return (), "NON_NUMERIC_PRICE", 0
        if not isinstance(volume, (int, float)) or volume < 0:
            return (), "INVALID_VOLUME", 0
        rows.append(
            EodDay(day_date, vals["close"], vals["open"], vals["high"], vals["low"], int(volume))
        )
    if not rows:
        return (), "NO_VALID_DAYS", dropped
    return tuple(rows), "", dropped


def _parse_stooq_csv(symbol: str, raw: bytes) -> Tuple[Tuple[EodDay, ...], str]:
    """Parse Stooq daily CSV (Date,Open,High,Low,Close,Volume) into EodDay rows."""
    try:
        text = raw.decode("utf-8").strip()
    except UnicodeDecodeError:
        return (), "PAYLOAD_MALFORMED"
    lines = text.splitlines()
    if len(lines) < 2:
        return (), "EMPTY_PAYLOAD"
    header = lines[0].strip().lower()
    if not header.startswith("date,"):
        return (), "PAYLOAD_MALFORMED"
    rows = []
    for line in lines[1:]:
        parts = line.strip().split(",")
        if len(parts) < 6:
            continue
        date_s, open_s, high_s, low_s, close_s, vol_s = parts[:6]
        # Stooq marks missing data with "N/D".
        if "N/D" in (open_s, high_s, low_s, close_s):
            continue
        if not all(_decimal_ok(v) for v in (open_s, high_s, low_s, close_s)):
            continue
        try:
            volume = int(float(vol_s))
        except ValueError:
            continue
        if volume < 0:
            continue
        rows.append(
            EodDay(date_s, close_s, open_s, high_s, low_s, volume)
        )
    if not rows:
        return (), "NO_VALID_DAYS"
    return tuple(rows), ""


def _fetch_one_symbol(
    symbol: str,
    transport: Transport,
    range_param: str,
    decision_cutoff: datetime,
) -> EodSymbolResult:
    """Fetch and validate one symbol's EOD bars.

    Pure per-symbol work with no shared state, so the batch can run symbols
    concurrently. A transport exception propagates (fail-stop), exactly as in
    the sequential version; HTTP-level failures become QUARANTINE/REJECT rows.

    Redundancy (handoff 2026-09-26): Yahoo is primary; if it fails (transport
    error or malformed payload), Stooq's free CSV is tried before giving up.
    The result's source_id says which source actually served the data.
    """
    received_at = datetime.now(timezone.utc)
    epoch = datetime(1970, 1, 1, tzinfo=timezone.utc)

    # Primary: Yahoo.
    url = YAHOO_CHART_URL.format(symbol=symbol, range_param=range_param)
    status, raw = transport(url)
    days: Tuple[EodDay, ...] = ()
    source_id = EOD_SOURCE_ID
    yahoo_ok = False
    yahoo_reason = ""
    dropped_null_days = 0
    if status == 200 and raw:
        days, reason, dropped_null_days = _parse_chart_payload(symbol, raw)
        yahoo_reason = reason
        if days:
            yahoo_ok = True
        elif reason == "SYMBOL_MISMATCH":
            # Wrong symbol entirely — don't fall back, it's not a source outage.
            return EodSymbolResult(
                symbol, SourceBatchStatus.REJECT, (reason,), (), "0" * 64,
                epoch, received_at,
            )

    # Fallback: Stooq free CSV (no key). Only when Yahoo failed.
    if not yahoo_ok:
        # Stooq needs an explicit date window; derive it from the cutoff.
        # range_param "5d" -> 7 calendar days; "3mo" -> 95 days. Generous is fine.
        window_days = 95 if range_param == FEATURE_YAHOO_RANGE else 7
        d2 = decision_cutoff.date()
        d1 = d2 - timedelta(days=window_days)
        stooq_url = STOOQ_CSV_URL.format(
            symbol=symbol.lower(),
            d1=d1.strftime("%Y%m%d"),
            d2=d2.strftime("%Y%m%d"),
        )
        s_status, s_raw = transport(stooq_url)
        if s_status == 200 and s_raw:
            s_days, _ = _parse_stooq_csv(symbol, s_raw)
            if s_days:
                days = s_days
                source_id = STOOQ_SOURCE_ID

    if not days:
        # Both sources failed — honest QUARANTINE, never invented.
        # Honest reason: a 200 payload that failed parsing is not a transport
        # failure (2026-12-22 null bar was masked as TRANSPORT_FAILED).
        if status == 404:
            reasons = ("SYMBOL_UNKNOWN",)
        elif status == 200 and yahoo_reason:
            reasons = (yahoo_reason,)
        else:
            reasons = ("TRANSPORT_FAILED",)
        return EodSymbolResult(
            symbol,
            SourceBatchStatus.QUARANTINE,
            reasons,
            (),
            "0" * 64,
            epoch,
            received_at,
        )
    payload_text = _canonical_payload(symbol, days)
    artifact_hash = sha256(payload_text.encode("utf-8")).hexdigest()
    # Point-in-time: last day's date must not be after the decision cutoff.
    last_day = max(days, key=lambda d: d.date)
    if last_day.date > decision_cutoff.date().isoformat():
        return EodSymbolResult(
            symbol, SourceBatchStatus.REJECT, ("FUTURE_DAY",), (), "0" * 64,
            epoch, received_at,
        )
    return EodSymbolResult(
        symbol, SourceBatchStatus.PASS, (), days, artifact_hash,
        # Real source as-of: the last trading day's date, NOT the moment
        # we asked. Stamping decision_cutoff here would make the freshness
        # gate trivially pass and misrepresent the data's actual age.
        datetime.fromisoformat(last_day.date + "T00:00:00+00:00"),
        received_at,
        source_id,
        dropped_null_days if source_id == EOD_SOURCE_ID else 0,
    )


def ingest_eod(
    symbols: Sequence[str],
    decision_cutoff: datetime,
    transport: Transport = _default_transport,
    prior_manifest_sha256: str = "0" * 64,
    range_param: str = DEFAULT_YAHOO_RANGE,
) -> Dict[str, object]:
    """Pull EOD daily bars for a watchlist and return a validated batch result.

    Returns a plain dict (schema-versioned) so callers are not coupled to a
    parsed dataclass. Each symbol's row carries its own PASS/QUARANTINE/REJECT
    status; the aggregate ``BatchManifest`` decides READY/INCOMPLETE/etc.
    ``range_param`` controls the Yahoo window (default 5d; use FEATURE_YAHOO_RANGE
    for a feature plane that needs 1/5/21-day history).
    """
    if not symbols:
        raise ValueError("eod watchlist cannot be empty")
    if decision_cutoff.tzinfo is None:
        raise ValueError("eod decision cutoff must be timezone-aware")
    if not isinstance(prior_manifest_sha256, str) or len(prior_manifest_sha256) != 64:
        raise ValueError("eod prior manifest hash invalid")

    results: list[EodSymbolResult] = []
    in_epoch = datetime(1970, 1, 1, tzinfo=timezone.utc)
    # Per-symbol fetches are independent: run them concurrently so one slow
    # Yahoo response does not stall the whole batch. Results are sorted by
    # symbol below, so ordering stays deterministic for tests and manifests.
    with ThreadPoolExecutor(max_workers=max(1, min(8, len(symbols)))) as ex:
        results = list(
            ex.map(
                lambda s: _fetch_one_symbol(s, transport, range_param, decision_cutoff),
                symbols,
            )
        )

    ordered = tuple(sorted(results, key=lambda item: item.symbol))
    source_results = tuple(
        SourceBatchResult(item.symbol, item.status, item.artifact_sha256, item.reason_codes)
        for item in ordered
    )
    manifest = build_batch_manifest(
        f"eod-{decision_cutoff.isoformat()}",
        tuple(sorted(symbols)),
        source_results,
        sha256(EOD_INGEST_VERSION.encode("utf-8")).hexdigest(),
        prior_manifest_sha256,
    )
    artifacts = {
        str(item.symbol): DataArtifact(
            artifact_id=f"eod-{item.symbol}",
            payload_kind="equity_daily",
            source_id=item.source_id,
            license_id="yahoo-public-reference"
            if item.source_id == EOD_SOURCE_ID
            else "stooq-public-reference",
            source_as_of=item.source_as_of,
            received_at=item.received_at,
            payload_sha256=item.artifact_sha256,
            synthetic=False,
            redistribution_allowed=False,
        )
        for item in ordered
    }
    return {
        "schema_version": EOD_INGEST_VERSION,
        "mode": "REAL_EOD_BATCH",
        "decision_cutoff": decision_cutoff.isoformat(),
        "batch_manifest_sha256": manifest.manifest_sha256,
        "batch_status": manifest.status.value,
        "manifest_reason_codes": list(manifest.reason_codes),
        "source_results": [
            {
                "symbol": item.symbol,
                "status": item.status.value,
                "reason_codes": list(item.reason_codes),
                "artifact_sha256": item.artifact_sha256,
                "days_count": len(item.days),
                "dropped_null_days": item.dropped_null_days,
                "last_day_close": item.days[-1].close if item.days else None,
                "last_day": item.days[-1].date if item.days else None,
                "days": [
                    {
                        "date": d.date, "close": d.close, "open": d.open,
                        "high": d.high, "low": d.low, "volume": d.volume,
                    }
                    for d in item.days
                ],
            }
            for item in ordered
        ],
        "artifacts": {
            symbol: {
                "artifact_id": artifact.artifact_id,
                "payload_kind": artifact.payload_kind,
                "source_id": artifact.source_id,
                "license_id": artifact.license_id,
                "synthetic": artifact.synthetic,
                "redistribution_allowed": artifact.redistribution_allowed,
                "payload_sha256": artifact.payload_sha256,
            }
            for symbol, artifact in artifacts.items()
        },
        "in_epoch": int(in_epoch.timestamp()),
    }


__all__ = [
    "EOD_INGEST_VERSION",
    "EOD_SOURCE_ID",
    "EodDay",
    "EodSymbolResult",
    "ingest_eod",
]