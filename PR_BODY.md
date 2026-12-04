Title: fix(rates): close Sentry W48 rates_desk.py findings F1–F9

Body:
Closes the rates-desk autopsy findings F1–F9 (Sentry W48), open since
Nov 18 — the module's fed-funds change and curve-slope fields were not
citable, and the nightly AM report declined to cite them.

- F1: fed-funds change is signed (+0.25 / -0.25 / 0.00) with baseline
  date/level and an explicit percentage-points unit.
- F2: DFEDTARU/L target range fetched (best-effort); policy_move_over_
  window (HIKE/CUT/NO_CHANGE/UNKNOWN) distinguishes a hike from drift.
- F3: units pinned — spread_10y_2y_bp (basis points), curve_slope as a
  ratio per year per the rates_futures contract. NOTE: curve_slope
  changes scale (0.035000 -> 0.000350); shape is unchanged.
- F4: nightly passes as_of=trading_day, never the wall clock.
- F5: candidates.py + dashboard read the real treasury_10y key; the
  DGS10 candidate and 10Y dashboard cell were silently dropped.
- F6: data_source names the route that actually served the data.
- F7: DFF/EFFR cross-check on latest common date; spread vintage flag;
  dead _lookback_dates removed; am_demo renders "pp" with baseline date.
- F8: 17 new deterministic tests; fixture now expects the signed change.
- F9: freshness gate validates as_of (missing/future/>4 days = STALE).

Tests: 1,409 passed, 51 subtests passed, 0 failed. Live FRED check
(as_of 2026-12-03): DFF 3.89, target 3.75-4.00, NO_CHANGE, 10Y 5.07%,
spread 21bp — corroborates the Dec 3 package.

No RoR touched; paper-only; no trade authorization.
