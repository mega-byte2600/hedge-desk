# [fix] Close the RoR-substitution escape in scripts/

Re-apply of `toby/ror-boundary-scripts-2026-11-27` @ `4d1e898` onto
current main (`c93bd89`); the old branch is on a pre-rewrite base and
cannot merge as-is. The escape has been live on main since 2026-11-26.

## What changed

- `tests/test_architecture_boundaries.py` scanned only `hedge_desk/`;
  it now scans `scripts/` too, with the coverage pinned by a new test.
- `scripts/real_nke_paper_trade.py` and `scripts/real_ccl_paper_trade.py`
  no longer call `estimate_risk_of_ruin` or construct validated risk
  inputs directly; both use the new demo-only
  `hedge_desk.demo.build_demo_risk_inputs` (explicit 0 RoR placeholder,
  labeled unvalidated — same posture as the frozen reference demo).
- `hedge_desk/demo.py`: `build_reference_plan` uses the new helper,
  identical args.

## Validation

- Full suite: 1,429 passed, exit 0 (main 1,428 + 1 new coverage pin).
- Negative control: the extended scan finds exactly the two offenders
  on current main; zero `estimate_risk_of_ruin` hits in `scripts/` here.
- No Risk of Ruin calculated/estimated/modified; `risk/ruin.py` and
  `risk/inputs.py` untouched.

## Review focus

Risk-control change — independent authorized approval required before
merge (repo AGENTS.md). Confirm the demo-only placeholder posture.
See `HANDOFF.md`.
