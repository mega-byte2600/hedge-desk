# [polish] Saturday good/better/best: market-context snapshot route, RV20 sample stdev, copy fixes

Re-apply of `toby/sat-polish-2026-12-05` onto current main `b4857d0`
(old branch predates the history rewrite; no open PR on it). No new
features. Paper-only; Risk of Ruin untouched.

## What changed

- `/api/market-context` serves the snapshot service (LOADING cold,
  last-good after) instead of fanning out to ~27 providers
  synchronously on the request thread. Production still times out at
  25s today; local route answers 200 in 0.000s.
- `realized_volatility_20d`: population → sample stdev, matching the
  pinned RV20 convention and the iv-inputs file (SPY reference case
  0.2784 pinned in tests). Financial-calculation change — needs
  independent review.
- Daily brief copy: seven desks / afternoon refresh (was six/morning),
  pinned by `tests/test_brief_copy.py`; app.js cache-bust re-dated.
- About source copy matches served copy; stale "in development" gone.
- Dead `broker_adapter` parameter removed from `make_auth_app`.

## Validation

Full suite 1,484 passed (0 failures/errors/skipped); node tests 60/60;
copy lint and ruff clean; app.js syntax checked via `.mjs` copy.
See `HANDOFF.md` for reviewer checks and the post-deploy <2s bar.
