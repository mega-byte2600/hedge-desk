# HANDOFF — Tuesday testing 2026-12-01

## What changed
- `tests/test_sqlite_thread.py` (new, 6 tests): coverage for
  `hedge_desk/sqlite_thread.py`, the thread-safety helpers behind the
  SQLite-backed membership/broker stores (`broker_link`, `membership`,
  `membership_audit`). No production code changed.

## Why
Module scan (140 modules) found `sqlite_thread` as the only production-path
module with no test mention — it guards the web console against HTTP 500s
on sign-in under concurrency (connection bound to the creating thread).
`data.pwb_news` looked uncovered but is covered via `hedge_desk.data`
re-exports in `test_pwb_news.py` (false positive). `schwab_setup`
(interactive local setup script) and `eod_demo` (demo script) remain
untested by design — not production paths.

## What was verified
- Full suite on main before the change: **1364 passed, 51 subtests
  passed, 0 failed** (51.09s).
- New tests alone: **6 passed** (0.09s).
- Named Tuesday suites (data integrations, Graham filter, real-estate,
  Yahoo/Stooq + FRED failover, workbench, options valuation/seed,
  premium/CSP): **237 passed**.
- Full suite with the new tests (this branch): **1370 passed, 51 subtests
  passed, 0 failed** — rerun before merge if main moves.
- No code shipped on main since the Nov 24 Tuesday run except data/brief
  refresh commits, so nothing else needed new coverage this week.
- No failures to fix this week. No new features (Tuesday rule).

## Reviewer must check before merge
- The re-entrancy test runs the guarded call in a thread with a 5s join
  timeout so a deadlock regression fails instead of hanging the suite —
  confirm that guard is acceptable as a test pattern.
- `test_serialized_holds_instance_lock_while_running` asserts on
  `RLock._is_owned()` (CPython private API) — acceptable white-box check,
  or drop it and keep the behavioral tests.
