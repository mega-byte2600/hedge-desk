# PR title
fix(cboe): send Referer header so the delayed-quotes chain stops 403ing

# PR body
## Problem
`cdn.cboe.com/api/global/delayed_quotes/options/{SYMBOL}.json` returns
403 for every request without a Cboe `Referer` header. The fix has been
queued since 2026-12-02 (re-applied 12-09, again here on current main
`c93bd89`) and production data_health showed Cboe/CSP DOWN on
2026-12-16.

## Change
- `hedge_desk/cboe_chain.py`: send `Referer: https://www.cboe.com/`.
  One header; fail-closed behavior unchanged.
- `tests/test_cboe_chain.py`: deterministic header test, no network.

## Verification (2026-12-18)
- Targeted: 11 passed.
- Live A/B: no Referer → 403; with Referer → 200 (SPY, 6.1 MB).
