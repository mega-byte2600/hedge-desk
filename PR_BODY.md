# PR title
fix(cboe): send Referer header so the delayed-quotes chain stops 403ing

# PR body
## Problem
`cdn.cboe.com/api/global/delayed_quotes/options/{SYMBOL}.json` returns 403
for every request without a Cboe `Referer` header, regardless of UA or
symbol (verified 2026-12-02: browser UA, `hedge-desk/1.0` UA, SPY and QQQ
all 403). The premium desk's live Cboe chain has been dark since at least
2026-11-25; the Dec 1 batch reported "No premium candidates tonight" on
this failure.

## Change
- `hedge_desk/cboe_chain.py`: `_single_attempt_transport` sends
  `Referer: https://www.cboe.com/` alongside the existing UA. One header;
  fail-closed behavior on non-200 / empty payload is unchanged.
- `tests/test_cboe_chain.py`: deterministic test asserting the Referer (and
  UA) are sent, via a stubbed `urlopen`. No network in tests.

## Verification (local, 2026-12-02)
- `pytest tests/test_cboe_chain.py`: 11 passed (incl. new test).
- Full suite `pytest tests/`: 1,365 passed, 0 failed.
- Live through the patched transport: SPY HTTP 200, 12,224 contracts,
  current price 738.17; `real_chain_income("SPY")` returns 40 income
  structures / 18-contract premium universe. QQQ also live (10,880
  contracts).

## Notes for reviewer
- No risk-model or sizing change; this restores a data feed only.
  Delayed-chain probabilities remain `REFERENCE_ONLY_DELAYED_DATA`
  (ADR-0008).
- Does not touch the Desk 7 Nov 13 snapshot or any batch artifact.
