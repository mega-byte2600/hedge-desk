# PR title
test: cover sec_filings_service fail-closed paths (Tuesday testing 2026-12-15)

# PR body
Tuesday testing run. Full suite green on origin/main (1428 passed,
51 subtests passed, 0 failed); coverage scan found
`hedge_desk.sec_filings_service` (Desk 5 SEC EDGAR submissions cache)
at 46%, with `_refresh` and `get_sec_filings` untested.

- New `tests/test_sec_filings_service.py`: 16 deterministic tests —
  malformed-payload rejection, unallowlisted/incomplete row skipping,
  five-filing cap, CIK_UNMAPPED without an SEC call, LIVE publishing
  with the mapped CIK, LIVE_NO_RECENT_FORMS, BLOCKED on fetch failure
  and malformed payload, per-symbol independence, symbol
  normalize/dedupe, background refresh on missing/stale, fresh-cache
  serving, and no double refresh. Module coverage 46% -> 100%.
- No production code changed. No new features.
- Full suite with the new tests: 1444 passed, 51 subtests passed,
  0 failed.
