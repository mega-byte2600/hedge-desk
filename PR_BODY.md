# [polish] Saturday 2026-12-26: market-context snapshot, RV20 sample stdev, copy + docs accuracy

Re-apply of `toby/sat-polish-2026-12-19` onto main `c757c37`, plus README
accuracy fixes. No new features. Paper-only; Risk of Ruin untouched.

- `/api/market-context` serves the snapshot service instead of building
  ~27 providers synchronously on the request thread.
- `realized_volatility_20d` uses sample stdev (pinned RV20 convention),
  reference-tested against real Dec 4 SPY closes (0.2784).
- Daily brief / About copy corrected and pinned by regression tests.
- Unused `broker_adapter` parameter removed from `make_auth_app`.
- `web/README.md` no longer claims shipped data is synthetic or tells
  readers to static-serve `web/`; root README lists Desk 7 and the ten
  shipped nav entries. `tests/test_docs_accuracy.py` pins both.

Validation: full suite 1,487 passed / 0 failed; `node --test
web/*.test.mjs` 60/60; `scripts/lint_copy.py` passed.

Review focus: see `HANDOFF.md` — RV20 needs independent review as a
financial-calculation change; after deploy verify served
`/api/market-context` < 2s.
