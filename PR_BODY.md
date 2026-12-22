# Tuesday testing 2026-12-22: market-context refresh fail-closed coverage

## What changed

Test-only. `tests/test_market_context_service.py` gains 10 deterministic tests covering `hedge_desk/market_context_service.py._refresh()` — the background refresh path behind `/api/market-context` — which had no tests at all (module coverage 51% → 100% statement + branch). No production code changed.

Pinned behavior: cold-refresh publish stamps (`trade_authorized=False`, `generated_at`, storage status); stored snapshot adopted only when no last-good exists and checked only once; non-dict stored value ignored; failed refresh fails closed to `BLOCKED` / `MARKET_CONTEXT_REFRESH_FAILED` when there is no last-good and never replaces a last-good when there is one; persist failure discards the fresh snapshot; fresh snapshots queue no refresh, stale ones queue exactly one.

## Validation

- Full suite on origin/main `353b459`: 1,428 passed, 51 subtests, 0 failed (total coverage 81%).
- Named Tuesday suites: 254 passed. `node --check` clean on 18 `web/*.js` files.
- Full suite on this branch: 1,438 passed, 51 subtests, 0 failed.
- Negative control: mutating the `BLOCKED` literal fails 2 new tests.

## Review focus

See `HANDOFF.md`. Two flags: a failed cold refresh serves `BLOCKED` for the full 900s refresh window before retrying (pinned as provider backoff — confirm intended), and `hedge_desk/console_report.py` is dead code with a stale docstring (left for Saturday polish).
