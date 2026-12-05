# HANDOFF — Saturday polish 2026-12-05 (toby/sat-polish-2026-12-05)

Base: origin/main `9359ea8` (Batch refresh — 2026-12-04), rebased
2026-12-05 from `657473e`. Branch is now 9 ahead / 0 behind main.
Rebase replayed all 8 commits cleanly, no conflicts. Supersedes
`toby/sat-polish-2026-11-28` (remote head `657473e`, pushed 2026-11-28
via the Git Data API script; no open PR on it — verified via the API
2026-12-05 — and it is left untouched on the server). This branch is
pushed under the new dated name because the push script creates a new
remote ref only and refuses to touch an existing branch.
Push route (this run): `hidden_files/push_branch_via_api.py` — all
commits reproduced byte-identically (SHA-verified before ref creation);
push outcome is recorded in the run log
(`hidden_files/2026-12-05-sat-polish.md`), not claimed here.
Supersedes: `toby/sat-polish-2026-10-31` (remote head `27fac64`, same
market-context fix, no open PR) and `toby/sat-polish-2026-10-24`
(commit `366246a`, same fix, built on a local-only base and never
pushed/merged — main still carried the stale copy).

## What changed (no new features)

### 1. Daily brief copy (2026-10-31, carried through both rebases)

- `web/app.js` — Daily brief subtitle: "research input from the six desks.
  Replaced every morning." → "from the seven desks. Replaced every
  afternoon." Fallback copy: "after the morning research run" → "after the
  afternoon research run." Reason: the daily pipeline runs seven desks and
  publishes from the 13:30 PT run, not the morning. Corroborated on main by
  `web/professional.js` ("seven-desk research architecture… Six evaluated
  workflows").
- `web/index.html` — app.js cache-bust `?v=20261004-sitewide` →
  `?v=20261107-brief-copy`, so the corrected copy is actually served.
- `tests/test_brief_copy.py` (new) — pins the corrected copy and fails on
  any return of "six desks", "every morning", or "morning research run" in
  `web/app.js`.

### 2. /api/market-context no longer blocks on the provider fan-out (2026-11-14)

- `hedge_desk/web_app.py` — the live route (`hedge-desk-web`, per
  `render.yaml` startCommand) ran `base_server._cached("market-context",
  build_market_context)` on the request thread. `build_market_context`
  calls ~27 providers sequentially (15s timeout each, `API_CACHE_SECONDS`
  15s), so every cold-cache hit blocked the request — measured 56.25s on
  the real provider fan-out, past the 30s probe timeout (the Nov 13 probe
  timed out at 30s). The non-blocking snapshot service already existed
  (`hedge_desk/market_context_service.py`) and `server.py` already used it,
  but Render never reaches `server.py`'s route: `web_app.application`
  intercepts `/api/market-context` first. The route now calls
  `get_market_context_snapshot()`: LOADING on cold start, last-good
  snapshot after, refresh in a background daemon thread. Same fix
  `server.py` already carries; this makes the production entry point match
  it. The now-unused `build_market_context` import is removed.
- `tests/test_live_data_plane_web.py` — the endpoint test now patches
  `web_app.get_market_context_snapshot`; new regression test
  `test_market_context_never_blocks_on_provider_fanout` patches the
  synchronous builder to raise and asserts the endpoint still answers 200
  with `LOADING` and `trade_authorized: false`. No behaviour change to the
  payload shape; cold start now honestly reports LOADING instead of hanging.

### 3. About page source copy now matches the served copy (2026-11-21)

- `web/app.js` — the About paragraph was dead copy at runtime:
  `web/ui-polish.js` rewrites the About card's first paragraph on every
  render (MutationObserver), so what `about()` returned was never read —
  and it had drifted stale, still calling Bonds & Rates "in development"
  after main shipped the Desk 7 indicator board (PR #169: `desk7()` route,
  "Indicator board · dated research snapshot", no "Coming soon" anywhere
  in `web/` anymore). Aligned to the served wording: "Emporion is an
  independent market research platform built around six specialized
  research workflows, explicit evidence requirements, deterministic
  controls, and human judgment." No user-visible change — the served copy
  is unchanged; the source now tells the truth.
- `tests/test_copy_quality.py` — new `AboutCopyConsistencyTests` pins the
  served wording in `app.js` and fails on any return of "in development"
  in `app.js`, so source and served copy cannot drift again.

### 4. Dead parameter removed from the auth factory (2026-11-28)

- `hedge_desk/auth_app.py` — `make_auth_app()` accepted `broker_adapter`
  but never read it: the Schwab surfaces are wired through
  `broker_store` / `broker_oauth` / `market_data_adapter`, and no
  production caller ever passed an adapter (only `tests/test_auth_app.py`
  passed `broker_adapter=None`). Vulture flagged it at 100% confidence;
  grep confirmed the only other mention was the docstring line. Removed
  from the signature, the docstring, and the test call site. No behaviour
  change — the parameter enabled nothing.
- Scan notes: vulture at 80% found nothing else; ruff F401/F841 clean
  across `hedge_desk/` + `scripts/`; all 23 first-party web files still
  referenced by an HTML page; no TODO/FIXME/XXX/HACK. The 60%-confidence
  vulture items are dataclass fields / public API methods, not dead code —
  left alone.

### 5. RV20 convention aligned to the pinned sample-stdev definition (2026-12-05)

- `hedge_desk/quantdesk/ml_options.py` — `realized_volatility_20d()`
  used `pstdev` (population stdev) while every other realized vol in the
  codebase (`features.realized_vol_21d`, `model_risk.realized_vol`) and
  the desk's pinned RV20 convention use the sample stdev: 20 closes, 19
  log returns, sample stdev x sqrt(252). The Dec 4 iv-inputs file records
  SPY realized_20d = 0.278371 for Nov 5–Dec 3; recomputed independently
  this run from the Yahoo closes printed in the Dec 4 nightly brief §5,
  sample gives 27.84% (exact match) and population gives 27.09% — so the
  quant-desk scorer understated RV by ~0.75pp (~2.7% relative) on that
  window. One-word change (`pstdev` → `stdev`); the docstring now pins
  the convention and names the reference case. This is the root cause
  behind the Dec 4 brief's RV20 non-reconciliation flag: the brief's own
  recomputation was the erroneous leg, and the file was correct — the
  code now agrees with the file instead of with the brief's error.
- `tests/test_quantdesk_ml_options.py` — new reference test reproduces
  the file's 27.84% from the real SPY closes (assertAlmostEqual to 4
  places, i.e. 0.2784; the population variant's 0.2709 fails the band).
  Per repo AGENTS.md rule 7 / ENGINEERING_LESSONS rule 7, a financial
  primitive gets an exact hand-computable reference case — this is that
  case, against an independent expectation (the committed iv-inputs
  file), not a self-consistency check.
- Scan notes (2026-12-05): vulture at 80% clean across `hedge_desk/` +
  `scripts/`; ruff full gating set (`E9`, `F`, `B`, `FA102`) clean;
  no TODO/FIXME/XXX/HACK; no "in development" / "Coming soon" /
  "risk-free" in web copy; the `2026-11` date strings in `web/` are
  provenance notes, comments, or test fixtures, not stale live data.
  Friday's branch (`toby/friday-rates-desk-f1-f9-2026-12-04`, F1–F9
  rates fix) touches `rates_desk.py` / `model_risk.py` / `nightly.py` /
  `data_quality.py` — this run did not edit those files, so no overlap.

## What was verified (2026-12-05, after rebase onto 9359ea8)

- Rebase: 8 commits replayed, 8 ahead / 0 behind `9359ea8`; clean, no
  conflicts. New commits this run: RV20 convention alignment (`63beb11`)
  + this handoff refresh — 10 ahead / 0 behind after both. All commits
  author + committer `Toby <toby@muse.ai>`.
- Full suite: `pytest tests/` — **1,484 tests, 0 failures, 0 errors,
  0 skipped** (junitxml; the `-q` summary line is not printed in this
  environment, as on 2026-11-20/21/27/28 — the count comes from the XML).
  `node --test web/*.test.mjs` — **60 passed, 0 failed**.
  `python3 scripts/lint_copy.py` — passed. `node --check` on
  `web/app.js` via the .mjs-copy method — OK.
- RV20 reference case verified two ways: (1) independent recomputation
  from the Dec 4 brief's printed SPY closes — sample 27.84%, population
  27.09%, file 27.84%; (2) the new unit test asserting 0.2784 to 4 places
  (population fails the band). `ruff check hedge_desk tests scripts`
  (full gating set) clean; vulture 80% clean.
- Local WSGI timing: NOT re-measured this run — the route code is
  unchanged since the 2026-11-28 measurement (0.001s cold / 0.000s warm,
  200 OK, status LOADING), and the regression test proving the
  synchronous builder is never invoked on the request path was re-run
  on this head as part of the 1,484-test suite (passing).
- Live probe 2026-12-05 ~07:55 PT: production `/api/market-context`
  still hangs — **http 000, 25.0s timeout**, 0 bytes. The fix is still
  NOT live; it lands only when this branch is reviewed, merged, and
  deployed. Success bar (Monday plan): served `/api/market-context`
  answers in under 2s, verified on the served site — merged alone does
  not count.
- In-flight check (repo AGENTS.md): no open PR on the superseded branch
  `toby/sat-polish-2026-11-28` or on Friday's
  `toby/friday-rates-desk-f1-f9-2026-12-04` (GitHub API, 2026-12-05);
  both still await Sol / push-lane review. This run's files
  (`hedge_desk/quantdesk/ml_options.py`,
  `tests/test_quantdesk_ml_options.py`) do not overlap Friday's branch.

## What was verified (2026-11-28, after rebase onto adcbb60)

- Rebase: 6 commits replayed, 6 ahead / 0 behind `adcbb60`; clean, no
  conflicts. New commits this run: broker_adapter removal (`03e6751`)
  + this handoff refresh — 8 ahead / 0 behind after both.
- Full suite: `pytest tests/` — **1,419 tests, 0 failures, 0 errors,
  0 skipped** (junitxml). `node --test web/*.test.mjs` — **60 passed,
  0 failed**. `python3 scripts/lint_copy.py` — passed. `node --check`
  on web/app.js via the .mjs-copy method — OK.
- Local WSGI timing re-measured on the rebased tree (fresh process,
  synchronous builder patched to raise if invoked):
  `/api/market-context` answers **0.001s cold / 0.000s warm, 200 OK,
  status LOADING** (`trade_authorized: false`); the synchronous builder
  is never invoked.
- Live probe 2026-11-28 ~07:55 PT: production `/api/market-context`
  still hangs — **http 000, 50.0s timeout**, 0 bytes. The fix is still
  NOT live; it lands only when this branch is reviewed, merged, and
  deployed. Success bar (Monday plan): served `/api/market-context`
  answers in under 2s, verified on the served site — merged alone does
  not count.
- Dead-code scans: vulture (min-confidence 80) one hit only
  (`broker_adapter`, removed above); ruff F401/F841 clean; web
  first-party files all referenced; no TODO/FIXME/XXX/HACK.
- In-flight check (repo AGENTS.md): no open PR on the superseded
  branch (API, 2026-11-28); the Friday branches
  (`toby/schwab-disclosure-2026-11-27`,
  `toby/ror-boundary-scripts-2026-11-27`) touch `web/app.js` /
  `tests/test_copy_quality.py` / `scripts/` — this run did not edit
  those files, so no overlap.

## What was verified (2026-11-27, after rebase onto 1510b12e)

- Rebase: 5 commits replayed, 5 ahead / 0 behind `1510b12e`; clean, no
  conflicts. Diff vs main unchanged in shape: `hedge_desk/web_app.py`
  (9 lines, route only), `tests/test_brief_copy.py` (new),
  `tests/test_live_data_plane_web.py` (regression test),
  `tests/test_copy_quality.py` (About consistency test), `web/app.js`
  (brief copy + About paragraph), `web/index.html` (cache-bust only),
  plus this handoff and `PR_BODY.md`.
- Full suite: `pytest tests/` — **1,419 tests, 0 failures, 0 errors,
  0 skipped** (exit 0; 1,368 collected + 51 subtests, confirmed via
  `--junitxml`; pytest's `-q` summary line is not printed in this
  environment, as on 2026-11-20/21). `node --test web/*.test.mjs` —
  **60 passed, 0 failed**.
- `python3 scripts/lint_copy.py` — copy-quality gate passed.
- `node --check web/app.js` — OK.
- Local WSGI timing re-measured on the rebased tree (fresh process,
  synchronous builder patched to raise if invoked):
  `/api/market-context` answers **0.001s cold / 0.000s warm, 200 OK,
  status LOADING** (`trade_authorized: false`); the synchronous builder
  is never invoked.
- Live probe 2026-11-27 ~07:54 PT: production `/api/market-context`
  still hangs — **http 000, 45.0s timeout**, 0 bytes. The fix is still
  NOT live; it lands only when this branch is pushed, reviewed, and
  merged. Success bar (Monday plan): served `/api/market-context`
  answers in under 2s, verified on the served site — merged alone does
  not count.

## What was verified (2026-11-21, after rebase onto 1743c27)

- Rebase: 4 commits replayed, 4 ahead / 0 behind `1743c27`; one conflict
  (`HANDOFF.md` only), resolved by keeping this branch's version and
  carrying main's Paper Outcome Ledger note forward verbatim. Diff vs main
  unchanged in shape plus the About fix: `hedge_desk/web_app.py` (9 lines,
  route only), `tests/test_brief_copy.py` (new),
  `tests/test_live_data_plane_web.py` (regression test),
  `tests/test_copy_quality.py` (About consistency test), `web/app.js`
  (brief copy + About paragraph), `web/index.html` (cache-bust only),
  plus this handoff and `PR_BODY.md`.
- Full suite: `pytest tests/` — **1,368 passed, 0 failed** (exit 0;
  1,368 collected = 1,368 progress dots, 0 F/E; pytest's `-q` summary
  line is not printed in this environment, cross-checked the same way as
  2026-11-20). `node --test web/*.test.mjs` — **60 passed, 0 failed**.
- `python3 scripts/lint_copy.py` — copy-quality gate passed.
- `cp web/app.js /tmp/syntax-check.mjs && node --check` — OK.
- Local WSGI timing re-measured on the rebased tree
  (`/tmp/mc_timing_20261121.py`, real provider fan-out):
  `/api/market-context` answers **0.00s, 200 OK, status LOADING** on a
  cold start (`trade_authorized: false`).
- Dead-code re-check: all 23 first-party `web/*.js` / `web/*.mjs` files
  (excl. `*.test.mjs`, excl. `web/vendor/`) referenced by an HTML page or
  imported by a referenced module — nothing to remove. No TODO / FIXME /
  XXX / HACK in first-party web or `hedge_desk/*.py` files.
- Served-state check: NOT re-probed today — production
  `/api/market-context` was still hanging at the 2026-11-20 probe and this
  branch is still unpushed/unmerged, so a re-probe would only re-confirm
  the known state. The fix lands only when this branch is pushed,
  reviewed, and merged.

## What was verified (2026-11-20, after rebase onto be1a24c)

- Rebase: 3 commits replayed, 3 ahead / 0 behind `be1a24c`; all three
  commits author + committer `Toby <toby@muse.ai>`. Diff vs main unchanged
  in shape: `hedge_desk/web_app.py` (9 lines, route only),
  `tests/test_brief_copy.py` (new), `tests/test_live_data_plane_web.py`
  (regression test), `web/app.js` (brief copy only — main's Desk 5/6/7
  `desks()` preserved), `web/index.html` (cache-bust only), plus this
  handoff and `PR_BODY.md`.
- `pytest tests/test_live_data_plane_web.py tests/test_brief_copy.py
  tests/test_market_context.py` — **9 passed**.
- `pytest tests/test_execution_gate.py tests/test_risk_and_decision.py
  tests/test_account_gate.py tests/test_portfolio_gate.py
  tests/test_data_integrations.py` — **129 passed, 7 subtests passed**.
- `node --check` on `web/app.js` (.mjs copy method) — OK.
- Local WSGI timing re-measured on the rebased tree: `/api/market-context`
  answers **0.00s, 200 OK, status LOADING** on a cold start
  (`trade_authorized: false`) — the synchronous builder is never invoked
  (regression test proves it by patching the builder to raise).
- Live probe 2026-11-20 ~11:00 PT: production `/api/market-context` still
  hangs — curl exit 28, 0 bytes in 35s. Control probe
  `/market-ticker.json` answered 200 in 0.99s, so the service is up and
  the hang is specific to the market-context route. The fix is still NOT
  live; it lands only when this branch is pushed, reviewed, and merged.
- PR #169 reconciliation: its Desk 5/6 + `market_context.py` changes are
  on main as `4dbde8a` (Nov 16); the rebase replayed over them with no code
  conflict in `web_app.py` (different regions) and no changes on main to
  the branch's test files. PR #169's own API state was not verifiable from
  this shell (private repo, no authed `gh` here) — not asserted.

## What was verified (2026-11-14, after rebase onto 6fa909b)

- Rebase: clean, 2 ahead / 0 behind `6fa909b`.
- Before/after, same measurement (`/tmp/mc_timing.py`, real provider
  fan-out, WSGI call timed): BEFORE (main) 56.25s, status DEGRADED;
  AFTER (branch) 0.00s, status LOADING. The background thread runs the
  real build; the response does not wait for it.
- `pytest tests/test_live_data_plane_web.py tests/test_market_context_api.py
  tests/test_market_context_service.py tests/test_market_context_storage.py
  tests/test_brief_copy.py tests/test_copy_quality.py` — 15 passed.
- `python3 scripts/lint_copy.py` — copy-quality gate passed.
- `node --test web/*.test.mjs` — 58 passed, 0 failed.
- `cp web/app.js /tmp/syntax-check.mjs && node --check` — OK (the `.mjs`
  method from `docs/ENGINEERING_LESSONS.md` rule 2).
- Dead-code re-check: all 29 first-party `web/*.js` / `web/*.mjs` files
  (excl. `*.test.mjs`, run by node) are referenced by `index.html` or
  imported by a referenced module — nothing to remove. No TODO / FIXME /
  XXX / HACK in first-party web or `hedge_desk/*.py` files.
- Desk 7 teardown hygiene: no remaining references to a rates dashboard in
  `web/`, `docs/`, or `README*` — the Nov 13 teardown left no dangling
  links or copy.
- In-flight check (2026-11-20): main has moved 96 commits past the old
  base. The one main commit touching the branch's files is `4dbde8a`
  (Desk 5/6 + SEC + Carpe DATA, Nov 16 — the PR #169 content); its
  `web_app.py` changes are in different regions from this branch's route
  change and replayed with no code conflict. The `web/app.js` conflict was
  the new `desks()` implementation, kept in full. No other main commit
  touched `hedge_desk/web_app.py`, `tests/test_live_data_plane_web.py`,
  or `tests/test_brief_copy.py` since the old base.
- Served-state check (2026-11-14): pending — browser task dispatched to
  read the served `/api/report` freshness (main `6fa909b` is the Nov 13
  batch); see run log `2026-11-14-sat-polish.md` for the result.

## Deliberately NOT changed

- `README_PUBLIC.md` "Six desks" — the public console's desk list (six
  evaluated workflows); a different, defensible count. Same for the
  Candidates page "six desk methods" copy. Desk 7 is an indicator board,
  not an evaluated engine output (`desks()` gives it "Dedicated indicator
  board" where the other six get "Latest evaluation"), so the six-workflow
  framing still holds.
- CORRECTION to the entry below as written in earlier rebases: the Bonds &
  Rates "Coming soon" tag no longer exists anywhere in `web/` — main's
  PR #169 shipped the Desk 7 board. The stale claim that remained was the
  About paragraph calling Desk 7 "in development"; that is what the
  2026-11-21 fix corrects (section 3 above). The "six evaluated workflows"
  framing (professional.js, desk-architecture.js subtitle, ui-polish.js:29,
  app.js:63, README_PUBLIC "Six desks") is internally consistent and was
  deliberately left alone for the fifth week.
- The Nov 13 daily brief's stale NVDA item (board investigation, superseded
  by Huang's resignation effective Nov 12) is published research content,
  not code polish; the republish question stays with the user. Not touched.
- No browser render verification of the copy fix: no live `/api/report`
  backend exists in this environment (same limitation as 2026-10-24).
  Copy verified at source level plus the regression test; visible on next
  deploy.

## Reviewer must check before merge

- The brief subtitle reads "seven desks / every afternoon" on the deployed
  page (cache-bust bump is what makes this visible).
- `/api/market-context` answers in well under a second on a cold start
  (LOADING first, then the snapshot once the background refresh lands);
  confirm no 30s probe timeout recurs after deploy.
- Confirm no other branch in flight re-introduces the old subtitle.
- RV20: confirm the quant-desk scorer's RV now matches the iv-inputs
  file — the reference test reproduces SPY 27.84% for Nov 5–Dec 3 from
  the real closes; the population-stdev variant (27.09%) must fail it.
  This is a financial-calculation change: it needs independent review
  before merge (repo AGENTS.md), not just the tests passing here.

---
## Carried forward from main (2026-11-20)

From PR #178 on, the nightly writes `artifacts/premium-ledger.jsonl`, the
append-only paper track record of the premium score. It is **not** ignored by
git. `scripts/run_nightly_batch.sh` stages it after each run.

**Batch committers (Toby lane):** add it to every "Batch refresh" commit
alongside `am-demo.html`, `am-report-latest.json` and the dated report:

    git add artifacts/premium-ledger.jsonl

Safety net: each dated `am-report-YYYY-MM-DD.json` also carries that night's
appended ledger rows (`premium_ledger.appended_rows`), so
`hedge_desk.premium_ledger.rebuild_from_reports` can rebuild the full ledger
from committed reports if the `.jsonl` is ever lost.
