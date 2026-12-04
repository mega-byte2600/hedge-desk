# Handoff — rates_desk.py F1–F9 closure (Sentry W48 autopsy)

Branch: `toby/friday-rates-desk-f1-f9-2026-12-04`
Base: main @ a628eef
Scope: Monday 2026-11-30 plan fallback target — Build 1 (purged harness)
still awaits the user's consolidated green-light, so Friday built the
fallback: closing the rates-desk findings F1–F9, open since Nov 18.

## What changed

- `hedge_desk/rates_desk.py` (schema `hedge-desk-rates-desk-1.1.0`)
  - F1: `fed_funds_change_over_window` is now signed (`+0.25` / `-0.25` /
    `0.00`), with `fed_funds_baseline_date`, `fed_funds_baseline_rate`,
    `fed_funds_change_pp`, `fed_funds_change_unit: "percentage_points"`.
  - F2: fetches DFEDTARU/DFEDTARL (best-effort); reports target range,
    target change, and `policy_move_over_window` (HIKE / CUT / NO_CHANGE /
    UNKNOWN). A DFF move alone is no longer presentable as a policy move.
  - F3: units pinned — `spread_10y_2y_bp` (canonical, `basis_points`;
    `spread_10y_2y_points` kept as a deprecated alias), `curve_slope` now
    a ratio per year (percents / 100 before the `rates_futures` call, per
    its ratios contract), `curve_slope_unit: "ratio_per_year"`. NOTE: the
    live `curve_slope` value changes scale (e.g. 0.035000 → 0.000350);
    `curve_shape` is unchanged (sign only).
  - F6: `data_source` is the route that actually served the series
    (skill-CLI / keyed JSON API / public CSV / cache), recorded per series
    in `fred_routes`; cache entries now store their route.
  - F7: DFF vs EFFR cross-check on the latest common date
    (`dff_effr_cross_check`, `dff_effr_difference_pp`, 0.05pp tolerance);
    `spread_dates_matched` + `spread_date_warning` when 2y/10y dates
    differ; dead `_lookback_dates` removed.
- `hedge_desk/nightly.py` (F4): `rates_environment` now called with
  `as_of=trading_day` (market time), never the wall clock.
- `hedge_desk/candidates.py` + `scripts/build_plotly_dashboard.py` (F5):
  read the real `treasury_10y` key (legacy key kept as fallback for
  archived reports); candidate dates now use each series' own date.
- `hedge_desk/am_demo.py` (F7): fed-funds change renders as `+0.25 pp`
  with its baseline date, not `0.25%`; spread reads the bp key.
- `hedge_desk/data_quality.py` (F9, version 1.2.0): `_check_fred_section`
  now validates `as_of` — missing/unparseable, future-dated, or >4
  calendar days old is STALE, not OK.

## What was verified

- Full suite: **1,409 passed, 51 subtests passed, 0 failed** (68s).
  New tests: 11 in `tests/test_rates_desk.py` (signed change, baseline,
  target HIKE/CUT/UNKNOWN, DFF/EFFR agree/disagree, spread vintage flag,
  pinned units, as_of), 4 in `tests/test_data_quality.py` (F9),
  1 in `tests/test_desk_feeds.py` (DGS10 candidate restored), 1 in
  `tests/test_am_demo.py` (pp suffix + baseline date).
- One pre-existing test needed a fix, not a weakening:
  `tests/test_data_health.py` called `quality_report` without `as_of`
  against a fixture pinned to 2026-11-20, so the new F9 rule correctly
  flagged it stale against the real today (Dec 4). The test now passes
  the fixture's fixed date, per the repo's fixed-clock discipline.
- Live check (real FRED via skill CLI, as_of 2026-12-03): DFF 3.89,
  target 3.75–4.00, policy NO_CHANGE, DFF/EFFR AGREE (0.00), 2Y 4.86 /
  10Y 5.07, spread 21bp, slope 0.000263 ratio/yr — all corroborate the
  Dec 3 research package (10Y 5.07%). `data_source` honestly reports
  `fred-skill-cli-json-api`.
- Dashboard `macro_panel` renders the 10Y cell and spread with the new
  keys (verified directly; the old keys rendered neither).

## Reviewer must check before merge

1. The `curve_slope` scale change (percent/yr → ratio/yr) is intended
   and labeled, but confirm no downstream reader divides it by 100
   again. `grep curve_slope` shows only `rates_desk` + tests.
2. `policy_move_over_window` derives HIKE/CUT from the DFEDTARU upper
   limit only — confirm that matches the desk's definition of a policy
   move (it is the target-range move, not the EFFR drift).
3. The 4-calendar-day STALE tolerance in `_check_fred_section`: Friday
   data checked Tuesday is OK; anything older is STALE. Confirm the
   tolerance fits the nightly cadence.
4. No RoR touched; no trades; paper-only. No main writes from this
   branch — review + merge stay with Sol / the push lane.
