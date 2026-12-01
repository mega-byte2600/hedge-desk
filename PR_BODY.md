# PR title
test: cover sqlite_thread helpers (Tuesday testing 2026-12-01)

# PR body
Tuesday testing run. Full suite green on main (1364 passed, 51 subtests
passed); this adds the one production-path coverage gap found by a
module scan: `hedge_desk.sqlite_thread` (thread-safety helpers behind
the SQLite membership/broker stores) had no tests.

- New `tests/test_sqlite_thread.py`: 6 tests — cross-thread connection
  use, serialized concurrent increments (8 threads x 125, exact count),
  re-entrant guarded calls, private-method exemption, RLock re-entrancy,
  lock-held-during-guarded-call.
- No production code changed. No new features.
- Full suite with the new tests: 1370 passed, 51 subtests passed,
  0 failed.
