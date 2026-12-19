# Toby handoff — Saturday polish re-apply (2026-12-19)

Branch: `toby/sat-polish-2026-12-19`, based on origin/main `b4857d0`
(Batch refresh — 2026-12-18). Supersedes `toby/sat-polish-2026-12-05`
(head `3c81415`, no open PR, left untouched): its five substantive
commits re-applied cleanly onto current main (history rewrite made the
old branch unmergeable); handoff-only commits dropped. No new features.
Paper-only; Risk of Ruin untouched.

## Changes

1. `/api/market-context` serves `get_market_context_snapshot()`
   (LOADING on cold start, last-good after, background refresh) instead
   of running `build_market_context` synchronously on the request
   thread (~27 providers, sequential). Same fix `server.py` already
   carries. Regression test proves the sync builder is never invoked.
   Files: `hedge_desk/web_app.py`, `tests/test_live_data_plane_web.py`.
2. `realized_volatility_20d` uses sample stdev (pinned RV20: 20 closes,
   19 log returns, sample stdev × sqrt(252)) instead of population
   stdev. Reference test reproduces the Dec 4 iv-inputs SPY value
   0.2784 from real closes; population variant (0.2709) fails the band.
   Files: `hedge_desk/quantdesk/ml_options.py`,
   `tests/test_quantdesk_ml_options.py`.
3. Daily brief copy: "seven desks. Replaced every afternoon" (was
   "six desks / every morning"); fallback copy fixed the same way;
   `tests/test_brief_copy.py` pins it. `web/app.js`, `web/index.html`
   (cache-bust `20261219-sat-polish`).
4. About source copy matches the copy `web/ui-polish.js` serves
   ("Emporion … six specialized research workflows …"); stale
   "in development" text removed; pinned in `tests/test_copy_quality.py`.
5. Removed unused `broker_adapter` parameter from `make_auth_app`
   (accepted, never read, no production caller).
   `hedge_desk/auth_app.py`, `tests/test_auth_app.py`.

## Verification (2026-12-19, on this branch)

- Full suite: 1,484 tests, 0 failures/errors/skipped (junitxml).
- `node --test web/*.test.mjs`: 60 passed, 0 failed.
- `scripts/lint_copy.py` passed; `ruff check hedge_desk tests scripts`
  clean; `node --check` on `.mjs` copy of `web/app.js` OK.
- Local WSGI `/api/market-context`: 200, 0.000s, status LOADING,
  trade_authorized false.
- Production probe 2026-12-19: `/api/market-context` still times out
  (http 000, 25s). The fix is NOT live until review + merge + deploy.
  Success bar after deploy: served route answers in under 2s.
- No browser render verification in this environment; copy verified at
  source + regression tests.

## Reviewer must check before merge

1. RV20 change is a financial-calculation change — independent review
   required (repo AGENTS.md), not just passing tests.
2. Market-context snapshot semantics: LOADING payload shape matches
   what `web/app.js` renders; background refresh starts on first hit.
3. After merge/deploy, verify served `/api/market-context` < 2s and
   brief/About copy on the served page (cache-bust bumped).
