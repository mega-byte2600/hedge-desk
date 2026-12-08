# PR title
test: cover short_interest_service fail-closed paths (Tuesday testing 2026-12-08)

# PR body
Tuesday testing run. Full suite green on origin/main (1428 passed,
51 subtests passed, 0 failed); coverage scan found
`hedge_desk.short_interest_service` (Desk 5 FINRA consolidated
short-interest cache) at 21%, only ever mocked elsewhere.

- New `tests/test_short_interest_service.py`: 12 deterministic tests —
  UNCONFIGURED (missing/partial credentials, symbol normalize/dedupe),
  latest-settlement selection and field mapping, NO_MATCHING_REPORT,
  per-symbol and token-failure BLOCKED, cached-LIVE serving, background
  refresh on missing/stale rows, and status aggregation
  (PARTIAL / NO_MATCHING_REPORT / BLOCKED). Module coverage 21% -> 96%.
- No production code changed. No new features.
- Full suite with the new tests: 1440 passed, 51 subtests passed,
  0 failed.
