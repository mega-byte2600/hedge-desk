# Toby handoff — Cboe Referer fix, re-applied on current main

Branch: `toby/friday-cboe-referer-2026-12-18`
Base: `c93bd89` (main, 2026-12-17 close ticker)
1 ahead / 0 behind. No PR opened here; Sol / the user's other model
owns PR → review → merge.

Re-apply of `toby/wednesday-cboe-referer-2026-12-09` @ `8752ac4`
(cherry-pick, clean) inside the week's land-the-queue target
(Monday plan 2026-12-14). The Dec 9 branch is now ~9 days behind
main; this branch supersedes it. Production data_health was RED
(Cboe/CSP DOWN) at the Wednesday 2026-12-16 check.

## Changes
- `hedge_desk/cboe_chain.py`: `_single_attempt_transport` sends
  `Referer: https://www.cboe.com/` alongside the existing UA.
  cdn.cboe.com 403s every request without it. Fail-closed behavior
  unchanged.
- `tests/test_cboe_chain.py`: deterministic `CboeTransportHeaderTests`
  (stubbed urlopen, asserts Referer + UA). No network in tests.
- `HANDOFF.md` / `PR_BODY.md`: this handoff.

## Verification (2026-12-18)
- `pytest tests/test_cboe_chain.py`: 11 passed.
- Live A/B today against cdn.cboe.com SPY delayed quotes:
  no Referer → 403; with Referer → 200 (6,097,335 bytes).
  Same result as 2026-12-02, 12-09, and 12-16 checks.
- Full suite not re-run on this branch: the code diff is identical
  to the Dec 9 branch (full suite 1,429 passed then) and main has
  moved only by ticker/batch/brief commits since; targeted suite
  above is the changed surface. Reviewer/CI runs the full gate.

## Reviewer checks before merge
1. Confirm the one-header diff; no risk/sizing change.
2. After merge + deploy, confirm `/api/health` Cboe/CSP leave DOWN.
3. Old branches `toby/wednesday-cboe-referer-2026-12-02` and
   `-2026-12-09` are superseded; deletion is the owner's call.
