# PR title
fix(cboe): send Referer header so the delayed-quotes chain stops 403ing (re-applied on rewritten main)

# PR body
## Problem
`cdn.cboe.com/api/global/delayed_quotes/options/{SYMBOL}.json` returns 403
for every request without a Cboe `Referer` header. The fix was pushed
2026-12-02 on `toby/wednesday-cboe-referer-2026-12-02` but never merged,
and main's history rewrite after 2026-12-07 left that branch diverged
(merge-base 2026-11-18). Production `/api/health` is RED
(Options/Cboe=DOWN, Options/CSP scan=DOWN).

## Change
- `hedge_desk/cboe_chain.py`: send `Referer: https://www.cboe.com/`.
  One header; fail-closed behavior unchanged.
- `tests/test_cboe_chain.py`: deterministic header test, no network.
- Refresh stale `HANDOFF.md` / `PR_BODY.md` copies.

## Verification (2026-12-09)
- Targeted: 11 passed. Full suite: 1,429 passed, 51 subtests, 0 failed.
- Live patched transport: SPY 200, 14,164 contracts.
