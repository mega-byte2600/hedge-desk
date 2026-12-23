# Fix Yahoo null-bar batch outage: drop-and-count incomplete EOD/WTI bars

## What changed
- Yahoo emits a null bar for 2026-12-22 across equity symbols (5d + 3mo); the strict EOD parser rejected the whole series, Stooq fallback returns a JS-challenge page, and the Dec 22 nightly batch quarantined all 7 symbols. The 3mo feature window would keep failing for ~3 months.
- `eod_ingest`: incomplete bars dropped and counted (`dropped_null_days` per symbol, vix_regime precedent); zero valid bars still quarantines; parse failures report their real reason code instead of masked `TRANSPORT_FAILED`. Freshness gate still sees the real last valid day.
- `oil_desk`: same strict-null fix for WTI closes (preventive; no null in WTI today).
- Dec 22's close remains absent from Yahoo features (one-session shift), disclosed via `dropped_null_days` — never invented.

## Validation
- Live `ingest_eod` (7 symbols, 3mo): READY_FOR_RESEARCH, all PASS, dropped_null_days=1 each — was REJECTED/all-quarantine before.
- Full suite 1,431 passed (main 1,428 + 3 net new); `git diff --check` clean.

## Review focus
See `HANDOFF.md`: drop-and-count policy for missing sessions in feature windows; merge order vs. RoR boundary and Cboe Referer branches.
