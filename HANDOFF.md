# HANDOFF — Close the RoR-substitution escape in scripts/ (toby/friday-ror-boundary-2026-12-18)

Base: main `c93bd89` (Ticker feed refresh — 2026-12-17 16:26 ET).
Branch is 1 ahead / 0 behind main. No PR opened from this environment;
Sol / the user's other model owns PR → independent review → merge.

This is a re-apply of `toby/ror-boundary-scripts-2026-11-27` @ `4d1e898`
onto current main (cherry-pick, clean; the old branch sits on a
pre-rewrite base ~291 behind and cannot merge as-is). Friday 2026-12-18
build inside the week's target: land the queue, RoR first (Monday plan
2026-12-14; Thursday audit 2026-12-17 confirmed the escape still live).

Risk-control change: per repo AGENTS.md, an agent may implement and test
a risk-control change but may NOT approve its own risk-control change
for release. Independent authorized approval required before merge.
No Risk of Ruin was calculated, estimated, inferred, modified, or
substituted by this run: the fix REMOVES the RoR calculation outside
the conventional boundary.

## The gap

`tests/test_architecture_boundaries.py` scanned only `hedge_desk/` for
`estimate_risk_of_ruin` calls. `scripts/real_nke_paper_trade.py:103`
and `scripts/real_ccl_paper_trade.py:96` called it, wrapped the result
in `build_validated_risk_inputs` (model "0.1.0-unvalidated", validator
"classic-vv-fixture-validator"), and approved a paper-trade plan from
it — untested because `scripts/` was outside the scan. Demo scripts
only (not on any schedule), but any future script could do the same
and the boundary test would stay green.

## What changed

- `hedge_desk/demo.py` — new `build_demo_risk_inputs(...)`: the single
  demo-only construction path for validated risk inputs. It does NOT
  estimate RoR; both RoR slots carry an explicit `Decimal("0")`
  placeholder with unvalidated model/validator labels.
  `build_reference_plan` now uses it (identical args, no behavior
  change to the frozen fixture).
- `scripts/real_nke_paper_trade.py`, `scripts/real_ccl_paper_trade.py`
  — removed the `estimate_risk_of_ruin` import + call and the direct
  `build_validated_risk_inputs` construction; both use
  `build_demo_risk_inputs`. Docstrings corrected; printed RoR line
  reads "demo placeholder 0 (not computed)".
- `tests/test_architecture_boundaries.py` — `python_sources()` now
  scans `hedge_desk/` AND `scripts/`; new
  `test_boundary_scan_covers_scripts` pins that coverage so the scan
  cannot silently narrow again.

## Behavior change, plainly

The scripts' decisions no longer depend on a computed RoR. With the
placeholder 0 the RoR-limit check passes and the decision reflects
only the other gates — same posture as the frozen reference demo.
These scripts demonstrate the paper lifecycle; their decisions are
mechanics demos, not risk approvals. No production path changes.

## Verified 2026-12-18 on this branch

- Full suite: `PYTHONPATH=. pytest tests/ -q` — **1,429 passed,
  exit 0** (main was 1,428 on Tuesday 2026-12-15; +1 is the new
  scan-coverage pin).
- Boundary suite alone: 6/6 OK.
- Negative control: scanning current main's `scripts/` with the
  extended rule finds exactly the two offenders
  (`real_ccl_paper_trade.py:96`, `real_nke_paper_trade.py:103`);
  on this branch `grep estimate_risk_of_ruin scripts/` = zero hits.
- `py_compile` clean on both scripts, `demo.py`, and the test file.
- Not run end-to-end: the scripts fetch live Cboe data and their
  contracts are long expired; verification is static + full suite.

## Deliberately NOT changed

- `hedge_desk/risk/ruin.py` and `hedge_desk/risk/inputs.py` untouched.
- No schedule, web, or data changes. No RoR value touched anywhere.

## Reviewer must check before merge

- Demo-only RoR posture acceptable (explicit 0 placeholder, labeled
  unvalidated, printed as such).
- Independent authorized approval (risk-control change).
- After merge, the old branch `toby/ror-boundary-scripts-2026-11-27`
  is superseded; deletion is the owner's call.
