# Toby handoff — Cboe Referer fix, re-applied on current main

Branch: `toby/wednesday-cboe-referer-2026-12-09`
Base: `89750e6` (main, 2026-12-08 close ticker; ticker-only commits since)

## Why a new branch
The original fix branch `toby/wednesday-cboe-referer-2026-12-02` (34e1ec0)
no longer merges: main's history was rewritten after 2026-12-07 (Monday's
main head c97e75e is not an ancestor of current main; merge-base with the
old branch is now 2026-11-18, +155/-244). This branch re-applies the same
patch onto current main. The old branch can be closed once this lands.
The same divergence applies to the other queued toby/* branches
(sat-polish-2026-12-05 +217/-244, friday-rates +189/-244 at check time).

## Changes
- `hedge_desk/cboe_chain.py`: `_single_attempt_transport` sends
  `Referer: https://www.cboe.com/` alongside the existing UA.
  cdn.cboe.com 403s every request without it (verified 2026-12-02,
  re-verified 2026-12-09). Fail-closed behavior unchanged.
- `tests/test_cboe_chain.py`: deterministic `CboeTransportHeaderTests`
  (stubbed urlopen, asserts Referer + UA). No network in tests.
- `HANDOFF.md` / `PR_BODY.md`: replaced stale desk6 copies carried on main.

## Verification (2026-12-09)
- `pytest tests/test_cboe_chain.py`: 11 passed.
- Full suite `pytest tests/`: 1,429 passed, 51 subtests passed, 0 failed.
- Live through patched transport: SPY HTTP 200, 14,164 contracts
  (payload last_trade_time 2026-12-08T16:00, current_price 720.26 —
  delayed snapshot, not intraday-fresh at check time).
- Served production before merge: `/api/health` data_health RED
  (Options/Cboe=DOWN, Options/CSP scan=DOWN), artifact_age_hours 35.0 —
  the Dec 8 batch did not land on main (last batch commit is Dec 7 close).

## Reviewer checks before merge
1. Confirm the one-header diff; no risk/sizing change.
2. After merge + deploy, confirm `/api/health` Cboe/CSP leave DOWN and
   the next batch carries premium candidates again.
