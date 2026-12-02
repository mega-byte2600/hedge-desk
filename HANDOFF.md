# Handoff — toby/wednesday-cboe-referer-2026-12-02

## What changed
- `hedge_desk/cboe_chain.py` — `_single_attempt_transport` now sends
  `Referer: https://www.cboe.com/` alongside `User-Agent: hedge-desk/1.0`.
  One header, no other behavior change.
- `tests/test_cboe_chain.py` — new `CboeTransportHeaderTests` (1 test):
  stubs `urlopen`, asserts the Referer and UA are sent. Deterministic, no
  network.

## Why
`cdn.cboe.com/api/global/delayed_quotes/options/{SYMBOL}.json` 403s every
request without a Cboe Referer — verified 2026-12-02 for browser UA,
`hedge-desk/1.0` UA, SPY and QQQ. Same request with the Referer returns 200
with live data. The premium desk's Cboe path was dark since at least
2026-11-25 (second consecutive Wednesday sweep showing 403); the Dec 1
20:54 batch reported "No premium candidates tonight" on this failure.

## What was verified (local, 2026-12-02)
- `pytest tests/test_cboe_chain.py` — 11 passed (incl. the new test).
- `pytest tests/` (full suite, `PYTHONPATH=.`) — 1,365 passed, 0 failed
  (1,364 on Dec 1 + the 1 new test).
- Live, through the patched default transport: SPY chain HTTP 200,
  12,224 contracts, current price 738.17, timestamp 2026-12-02 16:01:27.
- Live, end to end: `real_chain_income("SPY", now)` — 40 income structures,
  18-contract premium universe (Jan 8 2027 expiry, 37 DTE).
- QQQ chain also live via the same header (10,880 contracts).
- `scripts/scorecard.py` structural check still satisfied
  (`_default_transport = with_retries(` unchanged).

## What the reviewer must check before merge
- The Referer is the only behavior change; the fail-closed path on
  non-200 / empty payload is untouched (`real_chain_income` still raises
  `ValueError("cboe fetch failed (status …)")`).
- No risk-model or sizing change: this restores a data feed, it does not
  change any calculation. Delayed-chain probabilities stay
  `REFERENCE_ONLY_DELAYED_DATA` per ADR-0008.
- Confirm no other caller depended on the 403 (e.g. a test or script that
  treats Cboe-down as a signal). None found in-repo; the Dec 1 batch's
  "No premium candidates" note was a symptom, not a dependency.
- This branch does not touch main, does not open a PR, and does not change
  the Desk 7 Nov 13 snapshot (refresh remains the user's open decision).

## Related
- Wednesday API sweep 2026-12-02: 23 ok / 0 down (was 20 ok / 3 down on the
  pre-fix probe shape). Raw:
  `~/workspace/goals/fully-automated-trade-desk/hidden_files/wednesday-api-2026-12-02/health-raw-2026-12-02.json`
- Kalshi "4-night failure" was a separate query bug, not an outage: nightly
  runs used `series_ticker=KXFEDDECISION-26DEC` (an event ticker as a series
  ticker). Correct query is `series_ticker=KXFEDDECISION` + filter
  `event_ticker=KXFEDDECISION-26DEC`. No code change needed — the
  rates-refresh script already uses the correct query. Tonight's nightly run
  should use it; Dec 9 meeting H25 last $0.94 as of 2026-12-02 ~08:00 PT.
