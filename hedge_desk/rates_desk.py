"""Real rates/bond desk on FRED daily data (free, official).

Pulls the Federal Reserve's own daily series (FRED CSV) and reports the actual
rate environment: the fed-funds effective rate, a benchmark treasury yield, the
nominal curve's short-vs-long shape, and the observed change in the fed funds rate
across the lookback window. All arithmetic is the already-tested closed-form in
``hedge_desk.rates_futures`` (curve_slope / curve_shape).

Honesty boundary:
- These are OBSERVATIONS of official FRED data, not a forecast and not advice.
- A change in the fed funds rate is reported as a measured fact from the series.
  This rhythm is context for the overnight desk; it is not a directional trade.
- No order is placed; this desk makes no trade_authorized decision.

Source: https://fred.stlouisfed.org/graph/fredgraph.csv?id=<SERIES>&cosd=..&coed=..
License: FRED data is free for many uses; this is reference use of official
series and retains no redistributed payload.
"""

from __future__ import annotations

import datetime as _dt
import json
import os
import subprocess
import urllib.error
import urllib.request
from decimal import Decimal, InvalidOperation
from pathlib import Path
from typing import Callable, Dict, Tuple

from hedge_desk.rates_futures import curve_shape, curve_slope

FRED_CSV_URL = (
    "https://fred.stlouisfed.org/graph/fredgraph.csv?id={series}"
    "&cosd={start}&coed={end}"
)
# Official FRED API (api.stlouisfed.org). The no-auth CSV endpoint above is the
# default; when FRED_API_KEY is set in the environment, the keyed JSON API is
# used instead — same official source, alternate route for networks where the
# CSV download stalls. Key is free at https://fred.stlouisfed.org/docs/api/api_key.html
FRED_API_URL = (
    "https://api.stlouisfed.org/fred/series/observations"
    "?series_id={series}&observation_start={start}&observation_end={end}"
    "&file_type=json&api_key={key}"
)
Transport = Callable[[str], Tuple[int, bytes]]

# Official FRED series ids.
FED_FUNDS = "DFF"          # effective federal funds rate, %
TEN_YEAR = "DGS10"         # 10-year treasury constant maturity, %
TWO_YEAR = "DGS2"          # 2-year treasury constant maturity, %
SOFR = "SOFR"              # secured overnight financing rate (NY Fed via FRED), %
EFFR = "EFFR"              # effective federal funds rate (NY Fed via FRED), %
OBFR = "OBFR"              # overnight bank funding rate (NY Fed via FRED), %
FED_FUNDS_TARGET_UPPER = "DFEDTARU"  # fed funds target range, upper limit, %
FED_FUNDS_TARGET_LOWER = "DFEDTARL"  # fed funds target range, lower limit, %

# Route labels for the FRED fetch that actually served a series (F6: the
# artifact must name the route that served the data, never a hardcoded one).
ROUTE_SKILL_CLI = "fred-skill-cli-json-api"
ROUTE_KEYED_API = "fred-keyed-json-api"
ROUTE_PUBLIC_CSV = "fred-public-csv-http-200"
ROUTE_CACHE = "fred-cache"


def _default_transport(url: str) -> Tuple[int, bytes]:
    req = urllib.request.Request(url, headers={"User-Agent": "hedge-desk/1.0"})
    try:
        # FRED normally answers in <2s; the timeout is generous for cloud
        # networks where the first connection can be slow, and retries handle
        # transient stalls so the after-close batch stays bounded. The
        # certifi-backed context keeps verification ON with current roots so
        # modern chains (Sectigo E46, Entrust OV) are not spuriously rejected.
        import ssl

        try:
            import certifi

            ctx = ssl.create_default_context(cafile=certifi.where())
        except Exception:
            ctx = ssl.create_default_context()
        with urllib.request.urlopen(req, timeout=15, context=ctx) as resp:
            return resp.status, resp.read()
    except urllib.error.HTTPError as exc:
        return exc.code, exc.read()
    except Exception as exc:
        return 0, str(exc).encode("utf-8")


def _num(value: str) -> Decimal | None:
    value = value.strip()
    if value == "":
        return None
    try:
        parsed = Decimal(value)
        return parsed if parsed.is_finite() else None
    except (InvalidOperation, ValueError):
        return None


def _parse_fred_csv(raw: bytes) -> Tuple[Tuple[str, Decimal], ...]:
    """Parse a FRED CSV (two columns: observation_date, <series>)."""
    rows = []
    for line in raw.decode("utf-8").strip().splitlines():
        if line.startswith("observation_date"):
            continue
        if not line.strip():
            continue
        parts = line.split(",")
        if len(parts) < 2:
            continue
        value = _num(parts[1])
        if value is None:
            continue
        rows.append((parts[0], value))
    return tuple(rows)


def _parse_fred_json(raw: bytes) -> Tuple[Tuple[str, Decimal], ...]:
    """Parse the official FRED API JSON (observations: [{date, value}, ...])."""
    rows = []
    payload = json.loads(raw.decode("utf-8"))
    for obs in payload.get("observations", []):
        value = _num(str(obs.get("value", "")))
        if value is None:
            continue
        rows.append((str(obs.get("date", "")), value))
    return tuple(rows)


def _fred_url(series: str, start: _dt.date, end: _dt.date) -> Tuple[str, bool]:
    """Build the FRED fetch URL, preferring the keyed API when configured.

    Returns (url, is_keyed). The no-auth CSV endpoint is the default; when
    FRED_API_KEY is set, the official JSON API is used instead — same source,
    alternate route for networks where the CSV download stalls. The key lives
    only in the URL passed to the transport; never log the URL when keyed.
    """
    key = os.environ.get("FRED_API_KEY", "").strip()
    if key:
        return (
            FRED_API_URL.format(
                series=series,
                start=start.isoformat(),
                end=end.isoformat(),
                key=key,
            ),
            True,
        )
    return (
        FRED_CSV_URL.format(
            series=series, start=start.isoformat(), end=end.isoformat()
        ),
        False,
    )


def _skill_cli_path() -> Path | None:
    """Path to the FRED skill CLI, if installed on this machine.

    The CLI calls the official FRED JSON API using the securely-stored
    ``custom.fred`` credential (surrogate exchange — the raw key never touches
    this process). This is a machine-local route: it only exists where the
    skill is installed. Returns None elsewhere so the repo stays portable.
    """
    candidates = (
        Path.home() / "workspace" / "skills" / "fred" / "bin"
        / "fred_observations.py",
    )
    for p in candidates:
        if p.is_file():
            return p
    return None


def _fred_via_skill_cli(
    series: str, start: _dt.date, end: _dt.date
) -> Tuple[Tuple[str, Decimal], ...]:
    """Fetch FRED observations through the skill CLI (stored credential).

    Raises ValueError when the CLI is missing or returns no usable rows, so
    the caller can fall through to the next route.
    """
    cli = _skill_cli_path()
    if cli is None:
        raise ValueError("fred skill CLI not installed")
    # Ask for enough observations to cover the window; FRED returns latest
    # first, so over-fetch then filter to [start, end].
    span_days = max((end - start).days, 1)
    limit = str(min(max(span_days * 2, 120), 2000))
    try:
        proc = subprocess.run(
            ["python3", str(cli), series, f"--limit={limit}"],
            capture_output=True,
            text=True,
            timeout=90,
        )
    except (OSError, subprocess.SubprocessError) as e:
        raise ValueError(f"fred skill CLI failed: {e}") from e
    if proc.returncode != 0:
        raise ValueError(f"fred skill CLI exit {proc.returncode}")
    try:
        payload = json.loads(proc.stdout or "{}")
    except ValueError as e:
        raise ValueError(f"fred skill CLI bad JSON: {e}") from e
    obs = payload.get(series)
    if isinstance(obs, dict) and "error" in obs:
        raise ValueError(f"fred skill CLI: {obs['error']}")
    if not isinstance(obs, list):
        raise ValueError("fred skill CLI returned no observations")
    rows: list[Tuple[str, Decimal]] = []
    for o in obs:
        d = str(o.get("date", ""))
        if not (start.isoformat() <= d <= end.isoformat()):
            continue
        v = _num(str(o.get("value", "")))
        if v is None:
            continue
        rows.append((d, v))
    if not rows:
        raise ValueError(f"fred skill CLI: no rows for {series} in window")
    return tuple(sorted(rows))


def _cache_dir() -> Path | None:
    """Root dir for the FRED observation cache. None disables caching."""
    raw = os.environ.get("HEDGE_DESK_CACHE_DIR", "").strip()
    if raw.lower() in ("0", "false", "no", "off"):
        return None
    return Path(raw) if raw else Path("artifacts/.cache")


def _signed_pp(change: Decimal) -> str:
    """Format a rate change in percentage points with an explicit sign.

    F1: an unsigned "0.25" cannot distinguish a hike from a drift (or a cut).
    Zero prints as "0.00" (no sign); every nonzero change carries "+" or "-".
    """
    quantized = change.quantize(Decimal("0.01"))
    if quantized == 0:
        return "0.00"
    return f"{quantized:+}"


def fred_series_rows(
    series: str,
    start: _dt.date,
    end: _dt.date,
    transport: Transport = _default_transport,
    cache_dir: Path | None = None,
    retries: int = 3,
    route_sink: Dict[str, str] | None = None,
) -> Tuple[Tuple[str, Decimal], ...]:
    """Fetch one FRED daily series, caching the observation window on disk.

    FRED daily series move slowly; the after-close batch re-runs (idempotent)
    and the dashboard rebuild should not re-hit FRED every time. The cache is
    keyed by (series, start, end) so different lookback windows never collide.
    A cache hit returns the stored observations; a miss fetches, parses, and
    stores them atomically (tmp + rename). Transient transport failures are
    retried ``retries`` times with a short backoff; a persistent failure
    raises ValueError (fail closed) — a stale or missing cache is never
    silently served as fresh data.

    When ``route_sink`` is given, it is filled with the route that actually
    served this series (``{"route": ...}``) so the caller can label provenance
    honestly (F6) instead of hardcoding one route for every fetch.
    """
    cdir = _cache_dir() if cache_dir is None else cache_dir
    cache_file = (
        cdir / "fred" / series / f"{start.isoformat()}_{end.isoformat()}.json"
        if cdir is not None
        else None
    )
    if cache_file is not None and cache_file.is_file():
        try:
            payload = json.loads(cache_file.read_text(encoding="utf-8"))
            if (
                payload.get("series") == series
                and payload.get("start") == start.isoformat()
                and payload.get("end") == end.isoformat()
            ):
                if route_sink is not None:
                    # The cache records the route of the fetch that filled
                    # it; entries written before route tracking read as
                    # plain "fred-cache" rather than inventing a route.
                    route_sink["route"] = str(
                        payload.get("route") or ROUTE_CACHE
                    )
                return tuple(
                    (d, Decimal(v)) for d, v in payload.get("rows", [])
                )
        except (ValueError, KeyError, TypeError, ArithmeticError):
            pass  # corrupt cache entry -> fall through to a fresh fetch
    url, is_keyed = _fred_url(series, start, end)
    parse = _parse_fred_json if is_keyed else _parse_fred_csv
    last_status: int | None = None
    rows: Tuple[Tuple[str, Decimal], ...] = ()
    route: str | None = None
    # Route 2: no env key but the skill CLI is installed -> same official JSON
    # API via the securely-stored credential. Only when the caller is using the
    # default transport: an explicit transport (e.g. a test fake) is respected
    # as-is and never bypassed. Tried before the CSV because the CSV endpoint
    # stalls on networks where the API works.
    if (
        not is_keyed
        and transport is _default_transport
        and _skill_cli_path() is not None
    ):
        try:
            rows = _fred_via_skill_cli(series, start, end)
            route = ROUTE_SKILL_CLI
        except ValueError:
            rows = ()
    if not rows:
        last_exc: str | None = None
        for attempt in range(retries + 1):
            try:
                status, raw = transport(url)
                if status == 0 and raw:
                    last_exc = raw[:150].decode("utf-8", errors="replace")
            except Exception as exc:
                status, raw = 0, b""
                last_exc = f"{type(exc).__name__}: {str(exc)[:150]}"
            last_status = status
            if status == 200 and raw:
                rows = parse(raw)
                if rows:
                    route = (
                        ROUTE_KEYED_API if is_keyed else ROUTE_PUBLIC_CSV
                    )
                    break
                raise ValueError(f"fred series {series} has no observations")
            if attempt < retries:
                import time as _time
                _time.sleep(0.5 * (attempt + 1))
    if not rows:
        detail = f" (status {last_status})"
        if last_exc:
            detail += f" {last_exc}"
        raise ValueError(f"fred fetch failed for {series}{detail}")
    if route_sink is not None and route is not None:
        route_sink["route"] = route
    if cache_file is not None:
        try:
            cache_file.parent.mkdir(parents=True, exist_ok=True)
            tmp = cache_file.with_suffix(".tmp")
            tmp.write_text(
                json.dumps(
                    {
                        "series": series,
                        "start": start.isoformat(),
                        "end": end.isoformat(),
                        "route": route,
                        "rows": [[d, str(v)] for d, v in rows],
                    }
                ),
                encoding="utf-8",
            )
            os.replace(tmp, cache_file)
        except OSError:
            pass  # cache write failure must never fail the batch
    return rows


def _rows_or_none(series_id, start, end, transport, routes):
    """Best-effort window fetch for a reference series (F2/F7).

    Returns the rows, or None when the series cannot be fetched — the caller
    reports the rate as unavailable rather than failing the whole
    environment. Records the serving route (or "unavailable") in ``routes``.
    """
    sink: Dict[str, str] = {}
    try:
        rows = fred_series_rows(
            series_id, start, end, transport, route_sink=sink
        )
    except ValueError:
        routes[series_id] = "unavailable"
        return None
    routes[series_id] = sink.get("route", "unavailable")
    return rows if rows else None


def rates_environment(
    lookback_days: int = 60,
    transport: Transport = _default_transport,
    as_of: _dt.date | None = None,
) -> Dict[str, object]:
    """Fetch the real rate environment and report the measured curve + fed change.

    Units are pinned in the artifact (F3): yields are percents; the fed-funds
    change and the target-range change are signed percentage points; the
    10y-2y spread is basis points; the curve slope is a ratio per year (the
    ``rates_futures`` contract takes yields as ratios, so FRED percents are
    divided by 100 before the slope call). ``as_of`` is the run's data date
    (F4: the nightly caller passes its trading day, never the wall clock).
    """
    if lookback_days < 1 or type(lookback_days) is not int:
        raise ValueError("lookback_days must be a positive integer")
    end = as_of or _dt.date.today()
    start = end - _dt.timedelta(days=lookback_days)
    routes: Dict[str, str] = {}

    def _fetch(series_id: str):
        sink: Dict[str, str] = {}
        rows = fred_series_rows(
            series_id, start, end, transport, route_sink=sink
        )
        routes[series_id] = sink.get("route", "unavailable")
        return rows

    # Fetch the fed funds series ONCE for the whole window via the shared
    # fred_series_rows path (CSV / keyed API / skill CLI). The earliest
    # observation is the prior-period baseline for the change, and the latest is
    # the current effective rate. Fail closed: a fetch failure raises instead
    # of fabricating a "0.00 change" in a published report.
    ff_series = _fetch(FED_FUNDS)
    if not ff_series:
        raise ValueError(f"fred series {FED_FUNDS} has no observations")
    ff_date, ff = ff_series[-1]
    ff_baseline_date, ff_earliest = ff_series[0]
    ff_change = ff - ff_earliest

    y2_rows = _fetch(TWO_YEAR)
    y10_rows = _fetch(TEN_YEAR)
    y2_date, y2 = y2_rows[-1]
    y10_date, y10 = y10_rows[-1]

    # Overnight reference rates (NY Fed via FRED). Best-effort: if any series
    # fails, the money-market section reports BLOCKED for that rate rather
    # than failing the whole rates environment.
    sofr_rows = _rows_or_none(SOFR, start, end, transport, routes)
    effr_rows = _rows_or_none(EFFR, start, end, transport, routes)
    obfr_rows = _rows_or_none(OBFR, start, end, transport, routes)
    sofr_date, sofr = sofr_rows[-1] if sofr_rows else (None, None)
    effr_date, effr = effr_rows[-1] if effr_rows else (None, None)
    obfr_date, obfr = obfr_rows[-1] if obfr_rows else (None, None)

    # F2: the FOMC target range (DFEDTARU/L) is the policy series — a move in
    # the target's upper limit is a hike or a cut; a move in DFF alone may be
    # drift. Best-effort like the other reference rates: a failed fetch
    # reports UNKNOWN rather than failing the environment.
    target_upper_rows = _rows_or_none(
        FED_FUNDS_TARGET_UPPER, start, end, transport, routes
    )
    target_lower_rows = _rows_or_none(
        FED_FUNDS_TARGET_LOWER, start, end, transport, routes
    )
    if target_upper_rows:
        target_date, target_upper = target_upper_rows[-1]
        target_baseline_date, target_baseline_upper = target_upper_rows[0]
        target_change = target_upper - target_baseline_upper
        if target_change > 0:
            policy_move = "HIKE"
        elif target_change < 0:
            policy_move = "CUT"
        else:
            policy_move = "NO_CHANGE"
    else:
        target_date, target_upper = None, None
        target_baseline_date, target_baseline_upper = None, None
        target_change = None
        policy_move = "UNKNOWN"
    target_lower = target_lower_rows[-1][1] if target_lower_rows else None

    # F7: DFF and EFFR are the same economic rate from two publishers — cross-
    # check them on their latest common date and say so; never silently
    # compare values from different dates.
    if ff_series and effr_rows:
        effr_by_date = dict(effr_rows)
        common = [d for d, _ in ff_series if d in effr_by_date]
        if common:
            check_date = common[-1]
            diff = dict(ff_series)[check_date] - effr_by_date[check_date]
            cross_check = (
                "AGREE" if abs(diff) <= Decimal("0.05") else "DISAGREE"
            )
        else:
            check_date, diff, cross_check = None, None, "UNAVAILABLE"
    else:
        check_date, diff, cross_check = None, None, "UNAVAILABLE"

    # 2y vs 10y slope (tenors in years) -> curve shape. F3: curve_slope takes
    # yields as ratios, so the FRED percents are divided by 100 first; the
    # slope is a ratio per year, labeled as such.
    slope = curve_slope(((2, y2 / 100), (10, y10 / 100)))
    shape = curve_shape(slope)
    spread_bp = (y10 - y2) * 100
    spread_dates_matched = y2_date == y10_date

    return {
        "schema_version": "hedge-desk-rates-desk-1.1.0",
        "mode": "REAL_FRED_RATES",
        "as_of": end.isoformat(),
        "fed_funds_effective_rate": str(ff),
        "fed_funds_latest_date": ff_date,
        "fed_funds_baseline_date": ff_baseline_date,
        "fed_funds_baseline_rate": str(ff_earliest),
        "fed_funds_change_over_window": _signed_pp(ff_change),
        "fed_funds_change_pp": _signed_pp(ff_change),
        "fed_funds_change_unit": "percentage_points",
        "fed_funds_target_upper": (
            str(target_upper) if target_upper is not None else None
        ),
        "fed_funds_target_lower": (
            str(target_lower) if target_lower is not None else None
        ),
        "fed_funds_target_date": target_date,
        "fed_funds_target_baseline_date": target_baseline_date,
        "fed_funds_target_baseline_upper": (
            str(target_baseline_upper)
            if target_baseline_upper is not None
            else None
        ),
        "fed_funds_target_change_over_window": (
            _signed_pp(target_change) if target_change is not None else None
        ),
        "fed_funds_target_change_unit": "percentage_points",
        "policy_move_over_window": policy_move,
        "dff_effr_cross_check": cross_check,
        "dff_effr_difference_pp": (
            _signed_pp(diff) if diff is not None else None
        ),
        "dff_effr_check_date": check_date,
        "treasury_2y": str(y2),
        "treasury_2y_date": y2_date,
        "treasury_10y": str(y10),
        "treasury_10y_date": y10_date,
        "spread_10y_2y_bp": str(spread_bp),
        # Deprecated alias for spread_10y_2y_bp, kept for existing readers
        # (dashboard script, archived reports) until they move to the bp key.
        "spread_10y_2y_points": str(spread_bp),
        "spread_10y_2y_unit": "basis_points",
        "spread_dates_matched": spread_dates_matched,
        "spread_date_warning": (
            None
            if spread_dates_matched
            else (
                f"2y as of {y2_date}, 10y as of {y10_date}: "
                "spread mixes vintages"
            )
        ),
        "curve_slope": str(slope),
        "curve_slope_unit": "ratio_per_year",
        "curve_shape": shape,
        "lookback_days": lookback_days,
        # Full observation windows for the dashboard's trend charts.
        "treasury_2y_history": [[d, str(v)] for d, v in y2_rows],
        "treasury_10y_history": [[d, str(v)] for d, v in y10_rows],
        # Overnight reference rates (NY Fed via FRED). None when BLOCKED.
        "sofr": str(sofr) if sofr is not None else None,
        "sofr_date": sofr_date,
        "effr": str(effr) if effr is not None else None,
        "effr_date": effr_date,
        "obfr": str(obfr) if obfr is not None else None,
        "obfr_date": obfr_date,
        "data_source": routes.get(FED_FUNDS, ROUTE_PUBLIC_CSV),
        "fred_routes": routes,
        "trade_authorized": False,
        "note": (
            "Observations of official FRED daily series. Fed funds/target "
            "change is a measured fact, not a forecast and not advice. No order "
            "placed."
        ),
    }


__all__ = [
    "rates_environment",
    "FED_FUNDS",
    "TEN_YEAR",
    "TWO_YEAR",
    "SOFR",
    "EFFR",
    "OBFR",
    "FED_FUNDS_TARGET_UPPER",
    "FED_FUNDS_TARGET_LOWER",
]