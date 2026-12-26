# Toby handoff — Saturday polish re-apply + docs accuracy (2026-12-26)

Branch: `toby/sat-polish-2026-12-26`, based on origin/main `c757c37`
(Daily research brief — 2026-12-25). Supersedes
`toby/sat-polish-2026-12-19` (head `4e94b65`, no open PR, left untouched):
its five substantive commits cherry-picked cleanly onto current main;
handoff/cache-bust commits replaced. No new features. Paper-only;
Risk of Ruin untouched.

## Changes

Re-applied from 2026-12-19 (unchanged):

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
   `tests/test_brief_copy.py` pins it. `web/app.js`.
   (Candidates "six desk methods" left alone — verified 2026-12-26:
   `web/report.json` evaluated projects are six; Desk 7 produces no
   candidates, so that count is accurate.)
4. About source copy matches the copy `web/ui-polish.js` serves
   ("Emporion … six specialized research workflows …"); stale
   "in development" text removed; pinned in `tests/test_copy_quality.py`.
5. Removed unused `broker_adapter` parameter from `make_auth_app`
   (accepted, never read, no production caller).
   `hedge_desk/auth_app.py`, `tests/test_auth_app.py`.

New 2026-12-26:

6. Docs accuracy. `web/README.md` told readers to serve `web/` with a
   plain static server, claimed "All shipped data is synthetic", and
   counted six research-desk views — all false. It now matches the root
   README/server (serve via `hedge_desk.server`, live/batch data or
   literal `data unavailable`, seven desks) and its verify block uses
   the `.mjs` node check + pytest. Root `README.md`: Desk 7 (Bonds &
   Rates) added to the MVP series; "Eight tabs" (incl. Scenario lab /
   Multi-agent desk, neither in the nav) replaced with the ten shipped
   nav entries. `tests/test_docs_accuracy.py` derives the nav labels
   from `web/index.html` and pins both READMEs to them.
7. `web/index.html` app.js cache-bust re-dated `20261226-sat-polish`.

## Verification (2026-12-26, on this branch)

- Full suite: 1,487 tests, 0 failures/errors/skipped (junitxml).
- `node --test web/*.test.mjs`: 60 passed, 0 failed.
- `scripts/lint_copy.py` passed; `node --check` on `.mjs` copy of
  `web/app.js` OK.
- No browser render verification in this environment; copy verified at
  source + regression tests. Production `/api/market-context` fix is
  NOT live until review + merge + deploy.

## Reviewer must check before merge

1. RV20 change is a financial-calculation change — independent review
   required (repo AGENTS.md), not just passing tests.
2. Market-context snapshot semantics: LOADING payload shape matches
   what `web/app.js` renders; background refresh starts on first hit.
3. After merge/deploy, verify served `/api/market-context` < 2s and
   brief/About copy on the served page (cache-bust bumped).
