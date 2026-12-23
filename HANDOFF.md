# Toby handoff — Yahoo null-bar batch outage fix (Wednesday APIs, 2026-12-23)

Branch: `toby/wednesday-yahoo-null-bar-2026-12-23`

## Root cause (verified live 2026-12-23)
Yahoo v8 chart emits a null bar for 2026-12-22 for every equity symbol
(SPY/AAL/F/NKE checked; 5d and 3mo ranges). `eod_ingest._parse_chart_payload`
rejected the entire series on any null price (`SERIES_HAS_NULL_PRICE`), the
Stooq fallback now returns a JS-challenge HTML page (HTTP 200, unparseable),
so all 7 watchlist symbols quarantined and the Dec 22 nightly batch rejected
fail-closed — dashboard still on the Dec 21 close. The null sits in the 3mo
feature window, so without this fix every nightly batch fails for ~3 months.
The quarantine reason was also masked as `TRANSPORT_FAILED`.

## Changes
- `hedge_desk/data/eod_ingest.py`: incomplete bars (null OHLC/volume) are
  dropped and counted (`dropped_null_days` in each `source_results` row),
  following the existing `vix_regime._parse_vix_chart` precedent. Zero valid
  bars still quarantines; a 200 payload that fails parsing now reports its
  real reason code (e.g. `NO_VALID_DAYS`), not `TRANSPORT_FAILED`. The
  freshness gate still sees the real last valid day, so a stale tail fails
  closed honestly. Note: Dec 22's close is absent from Yahoo's series, so
  1/5/21-day features shift by one session until/unless Yahoo backfills —
  disclosed via `dropped_null_days`, never invented.
- `hedge_desk/oil_desk.py`: same strict-null bug in `_parse_wti_closes`
  (WTI series itself had no null today — preventive, same class). Drops +
  counts; `dropped_null_days` added to output only when > 0 (vix pattern).
- Tests: `tests/test_eod_ingest.py` (+2: null middle bar PASS with
  dropped=1; all-null + Stooq-challenge quarantine with honest reason),
  `tests/test_oil_desk.py` (null-close test now expects drop+count; +1
  all-null raises).

## Verification
- Live: `ingest_eod` 7 symbols, 3mo range → READY_FOR_RESEARCH, all PASS,
  last_day 2026-12-23, dropped_null_days=1 each (was REJECTED/all-quarantine
  before the fix, reproduced same morning).
- Full suite: 1,431 passed, exit 0 (main 1,428 + 3 net new).
- `git diff --check` clean. No Risk of Ruin, risk-engine, or execution code
  touched. Paper-only unchanged.

## Reviewer checks before merge
1. Confirm drop-and-count (vs. reject) is the accepted policy for a missing
   session in feature windows — it matches vix/live-desk precedent, but the
   feature-shift disclosure is the judgment call.
2. Merge priority: this unblocks the nightly batch; Cboe Referer branch
   (`toby/friday-cboe-referer-2026-12-18`, prod Options/Cboe still DOWN,
   re-verified 403 without Referer / 200 with, 13,544 SPY contracts) and the
   RoR boundary branch remain ahead in the queue per Monday's plan.
3. After merge+deploy, confirm the next batch publishes and artifact age
   resets; Dec 22 close will still be absent from Yahoo features.

No production deployment or merge is performed from this branch.
