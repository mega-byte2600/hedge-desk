"""Deterministic tests for the real FRED rates desk (no network).

Sentry W48 autopsy F1-F9 closure tests live here: the signed fed-funds
change with its baseline (F1), the DFEDTARU/L target range and the
hike-vs-drift verdict (F2), pinned units (F3), as_of semantics (F4),
DFF/EFFR cross-check and spread vintage flags (F7), and honest route
provenance (F6). The fixture that used to bless the unsigned "0.25"
change now expects the signed "+0.25" (F8: the defect was the spec).
"""

import os
import unittest
from datetime import date
from decimal import Decimal

from hedge_desk.rates_desk import (
    _parse_fred_csv,
    rates_environment,
)


class _FakeTransport:
    def __init__(self, data):
        self.data = data  # series_id -> csv text

    def __call__(self, url):
        series = url.split("id=")[1].split("&")[0]
        csv = self.data.get(series, "observation_date,VALUE\n")
        return 200, csv.encode("utf-8")


def _base_data(**overrides):
    data = {
        "DFF": "observation_date,DFF\n2026-07-01,3.63\n2026-09-17,3.88\n",
        "DGS2": "observation_date,DGS2\n2026-09-17,4.67\n",
        "DGS10": "observation_date,DGS10\n2026-09-17,4.94\n",
        "EFFR": "observation_date,EFFR\n2026-07-01,3.63\n2026-09-17,3.88\n",
        "DFEDTARU": "observation_date,DFEDTARU\n2026-07-01,4.00\n2026-09-17,4.00\n",
        "DFEDTARL": "observation_date,DFEDTARL\n2026-07-01,3.75\n2026-09-17,3.75\n",
    }
    data.update(overrides)
    return data


class RatesDeskTests(unittest.TestCase):
    def setUp(self):
        # The FRED disk cache would leak fixtures between tests sharing a
        # window; disable it so each test exercises the fetch path.
        self._old_cache = os.environ.get("HEDGE_DESK_CACHE_DIR")
        os.environ["HEDGE_DESK_CACHE_DIR"] = "off"

    def tearDown(self):
        if self._old_cache is None:
            os.environ.pop("HEDGE_DESK_CACHE_DIR", None)
        else:
            os.environ["HEDGE_DESK_CACHE_DIR"] = self._old_cache

    def _run(self, data, **kwargs):
        kwargs.setdefault("lookback_days", 60)
        kwargs.setdefault("as_of", date(2026, 9, 17))
        return rates_environment(transport=_FakeTransport(data), **kwargs)

    def test_parse_fred_csv(self):
        raw = "observation_date,DFF\n2026-09-16,3.63\n2026-09-17,3.88\n".encode()
        rows = _parse_fred_csv(raw)
        self.assertEqual(len(rows), 2)
        self.assertEqual(rows[0][1], Decimal("3.63"))
        self.assertEqual(rows[-1][1], Decimal("3.88"))

    def test_rates_environment_reports_curve_and_change(self):
        result = self._run(_base_data())
        self.assertEqual(result["mode"], "REAL_FRED_RATES")
        self.assertEqual(result["fed_funds_effective_rate"], "3.88")
        # F1/F8: the change is signed, with its baseline dated and leveled.
        self.assertEqual(result["fed_funds_change_over_window"], "+0.25")
        self.assertEqual(result["fed_funds_change_pp"], "+0.25")
        self.assertEqual(result["fed_funds_change_unit"], "percentage_points")
        self.assertEqual(result["fed_funds_baseline_date"], "2026-07-01")
        self.assertEqual(result["fed_funds_baseline_rate"], "3.63")
        self.assertEqual(result["curve_shape"], "UPWARD_SLOPING")
        self.assertFalse(result["trade_authorized"])
        # F6: the route that served the data is named, not hardcoded.
        self.assertEqual(result["data_source"], "fred-public-csv-http-200")
        self.assertEqual(
            result["fred_routes"]["DFF"], "fred-public-csv-http-200"
        )

    def test_negative_change_is_signed(self):
        data = _base_data(
            DFF="observation_date,DFF\n2026-07-01,3.88\n2026-09-17,3.63\n",
        )
        result = self._run(data)
        self.assertEqual(result["fed_funds_change_over_window"], "-0.25")
        self.assertEqual(result["fed_funds_baseline_rate"], "3.88")

    def test_zero_change_prints_unsigned_zero(self):
        data = _base_data(
            DFF="observation_date,DFF\n2026-07-01,3.88\n2026-09-17,3.88\n",
        )
        result = self._run(data)
        self.assertEqual(result["fed_funds_change_over_window"], "0.00")

    def test_target_range_no_change(self):
        result = self._run(_base_data())
        self.assertEqual(result["fed_funds_target_upper"], "4.00")
        self.assertEqual(result["fed_funds_target_lower"], "3.75")
        self.assertEqual(result["fed_funds_target_date"], "2026-09-17")
        self.assertEqual(result["fed_funds_target_baseline_date"], "2026-07-01")
        self.assertEqual(result["fed_funds_target_baseline_upper"], "4.00")
        self.assertEqual(
            result["fed_funds_target_change_over_window"], "0.00"
        )
        self.assertEqual(result["policy_move_over_window"], "NO_CHANGE")

    def test_target_range_hike_is_a_hike_not_drift(self):
        data = _base_data(
            DFEDTARU="observation_date,DFEDTARU\n2026-07-01,3.75\n2026-09-17,4.00\n",
            DFEDTARL="observation_date,DFEDTARL\n2026-07-01,3.50\n2026-09-17,3.75\n",
        )
        result = self._run(data)
        self.assertEqual(
            result["fed_funds_target_change_over_window"], "+0.25"
        )
        self.assertEqual(result["policy_move_over_window"], "HIKE")

    def test_target_range_cut(self):
        data = _base_data(
            DFEDTARU="observation_date,DFEDTARU\n2026-07-01,4.25\n2026-09-17,4.00\n",
        )
        result = self._run(data)
        self.assertEqual(
            result["fed_funds_target_change_over_window"], "-0.25"
        )
        self.assertEqual(result["policy_move_over_window"], "CUT")

    def test_target_fetch_failure_is_unknown_not_a_verdict(self):
        data = _base_data()
        del data["DFEDTARU"]
        del data["DFEDTARL"]
        result = self._run(data)
        self.assertEqual(result["policy_move_over_window"], "UNKNOWN")
        self.assertIsNone(result["fed_funds_target_upper"])
        self.assertIsNone(result["fed_funds_target_change_over_window"])

    def test_dff_effr_agree_on_common_date(self):
        result = self._run(_base_data())
        self.assertEqual(result["dff_effr_cross_check"], "AGREE")
        self.assertEqual(result["dff_effr_difference_pp"], "0.00")
        self.assertEqual(result["dff_effr_check_date"], "2026-09-17")

    def test_dff_effr_disagreement_is_flagged(self):
        data = _base_data(
            EFFR="observation_date,EFFR\n2026-07-01,3.63\n2026-09-17,3.98\n",
        )
        result = self._run(data)
        self.assertEqual(result["dff_effr_cross_check"], "DISAGREE")
        self.assertEqual(result["dff_effr_difference_pp"], "-0.10")

    def test_dff_effr_unavailable_when_effr_missing(self):
        data = _base_data()
        del data["EFFR"]
        result = self._run(data)
        self.assertEqual(result["dff_effr_cross_check"], "UNAVAILABLE")
        self.assertIsNone(result["dff_effr_difference_pp"])
        self.assertIsNone(result["effr"])

    def test_units_are_pinned(self):
        result = self._run(_base_data())
        # Spread is basis points, named as such; the legacy key is an alias.
        self.assertEqual(result["spread_10y_2y_bp"], "27.00")
        self.assertEqual(result["spread_10y_2y_points"], "27.00")
        self.assertEqual(result["spread_10y_2y_unit"], "basis_points")
        # Slope is a ratio per year (percents / 100 before the call):
        # (0.0494 - 0.0467) / 8 = 0.0003375 -> 0.000338.
        self.assertEqual(result["curve_slope"], "0.000338")
        self.assertEqual(result["curve_slope_unit"], "ratio_per_year")
        self.assertTrue(result["spread_dates_matched"])
        self.assertIsNone(result["spread_date_warning"])

    def test_spread_date_mismatch_is_flagged(self):
        data = _base_data(
            DGS2="observation_date,DGS2\n2026-09-16,4.67\n",
        )
        result = self._run(data)
        self.assertFalse(result["spread_dates_matched"])
        self.assertIn("2026-09-16", result["spread_date_warning"])
        self.assertIn("2026-09-17", result["spread_date_warning"])

    def test_rates_environment_inverted_curve(self):
        data = _base_data(
            DGS2="observation_date,DGS2\n2026-09-17,5.10\n",
            DGS10="observation_date,DGS10\n2026-09-17,4.80\n",
        )
        result = self._run(data)
        self.assertEqual(result["curve_shape"], "INVERTED")
        self.assertTrue(result["spread_10y_2y_bp"].startswith("-"))
        self.assertEqual(result["spread_10y_2y_bp"], "-30.00")

    def test_as_of_sets_the_window_end(self):
        # F4: as_of is the run's data date; the window ends there.
        result = self._run(_base_data(), as_of=date(2026, 9, 17))
        self.assertEqual(result["as_of"], "2026-09-17")
        self.assertEqual(result["fed_funds_latest_date"], "2026-09-17")


if __name__ == "__main__":
    unittest.main()
