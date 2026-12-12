"""F1 (ADR-0010): Desk 5 forensic signals on real, dated SEC filings. Hermetic.

Fixtures are SEC EDGAR company-facts excerpts (public domain) for NVIDIA (CIK 1045810), Global
Payments (CIK 1123360) and Caterpillar (CIK 18230): the F1 concepts, periods ending 2020 or later,
with EVERY form kept, so the 10-Q, 8-K and proxy comparatives that repeat a 10-K value are present
exactly as SEC serves them. Reference values below are copied by hand from the 10-K rows
(accession numbers given) and divided by hand: they do not come from the module.
"""
import json
import unittest
from pathlib import Path

from hedge_desk import forensic_signals as F
from hedge_desk.data import sec_xbrl as X

FIX = Path(__file__).resolve().parent / "fixtures" / "sec"
NVDA_10K_FY26 = "0001045810-26-000021"      # filed 2026-02-25
GPN_10K_FY25 = "0001123360-26-000008"       # filed 2026-02-20
CAT_10K_FY25 = "0000018230-26-000008"       # filed 2026-02-13
AS_OF = "2026-12-01"


def load(name, mutate=None):
    raw = json.loads((FIX / f"{name}-companyfacts-f1.json").read_text())
    if mutate:
        mutate(raw)
    clean, _, reason = X.validate(raw)
    assert reason == "OK", reason
    return X.XbrlResult(status="LIVE", reason="OK", cik=str(raw["cik"]), entity=raw["entityName"],
                        fetched_at="2026-12-07T00:00:00+00:00", payload=clean)


def raw_rows(name, concept):
    raw = json.loads((FIX / f"{name}-companyfacts-f1.json").read_text())
    return raw["facts"]["us-gaap"][concept]["units"]["USD"]


def sig(out, sid):
    return next(s for s in out["signals"] if s["signal"] == sid)


def period(s, end):
    return next(p for p in s["periods"] if p["fiscal_year_end"] == end)


def ev(p, concept, end=None):
    return next(e for e in p["evidence"]
                if e["concept"] == concept and (end is None or e["period_end"] == end))


class RealFilingReferenceCases(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.nvda = F.scan(load("NVDA"), AS_OF)
        cls.gpn = F.scan(load("GPN"), AS_OF)
        cls.cat = F.scan(load("CAT"), AS_OF)

    def test_nvda_depreciation_strain_fy26(self):
        p = period(sig(self.nvda, "depreciation_strain"), "2026-01-25")
        self.assertEqual(p["capex_over_da"], round(6042000000 / 2843000000, 4))   # 2.1252
        self.assertEqual(ev(p, "PaymentsToAcquireProductiveAssets")["accession"], NVDA_10K_FY26)
        da = ev(p, "DepreciationDepletionAndAmortization")
        self.assertEqual((da["value"], da["filed"], da["period_start"]),
                         (2843000000, "2026-02-25", "2025-01-27"))

    def test_nvda_earnings_quality_fy26(self):
        p = period(sig(self.nvda, "earnings_quality"), "2026-01-25")
        accruals = (120067000000 - 102718000000) / ((206803000000 + 111601000000) / 2)
        self.assertEqual(p["accruals_ratio"], round(accruals, 4))                         # 0.109
        self.assertEqual(p["dso_days_year_end"], 65.0)
        self.assertEqual(p["sbc_over_revenue"], round(6386000000 / 215938000000, 4))     # 0.0296
        self.assertEqual(p["fcf"], 102718000000 - 6042000000)
        self.assertEqual(p["sbc_over_fcf"], round(6386000000 / 96676000000, 4))          # 0.0661
        self.assertEqual(p["inventory_growth_minus_revenue_growth"],
                         round(21403000000 / 10080000000 - 215938000000 / 130497000000, 4))  # 0.4686
        self.assertNotIn("missing", p)

    def test_nvda_commitments_values_and_concept_change(self):
        s = sig(self.nvda, "commitment_overhang")
        p = period(s, "2026-01-25")
        self.assertEqual(p["over_revenue"], round(22700000000 / 215938000000, 4))       # 0.1051
        self.assertEqual(p["over_inventory"], round(22700000000 / 21403000000, 4))      # 1.0606
        self.assertEqual(period(s, "2024-01-28")["evidence"][0]["concept"], "PurchaseObligation")
        self.assertEqual(s["concept_changes"],
                         ["PurchaseObligation -> "
                          "UnrecordedUnconditionalPurchaseObligationBalanceSheetAmount"])
        self.assertEqual(s["trend"], "NOT_COMPARABLE_CONCEPT_CHANGED")

    def test_gpn_depreciation_and_dso_fy25(self):
        self.assertEqual(period(sig(self.gpn, "depreciation_strain"), "2025-12-31")["capex_over_da"],
                         round(617769000 / 1229208000, 4))                            # 0.5026
        p = period(sig(self.gpn, "earnings_quality"), "2025-12-31")
        self.assertEqual(p["dso_days_year_end"], round(784174000 / 7705878000 * 365, 1))  # 37.1
        self.assertEqual(ev(p, "RevenueFromContractWithCustomerExcludingAssessedTax")["accession"],
                         GPN_10K_FY25)

    def test_cat_customer_financing_fy25(self):
        s = sig(self.cat, "customer_financing")
        self.assertEqual(s["status"], "COMPUTED")
        p = period(s, "2025-12-31")
        self.assertEqual(p["over_revenue"], round(458000000 / 67589000000, 4))          # 0.0068
        g = ev(p, "GuaranteeObligationsMaximumExposure")
        self.assertEqual((g["accession"], g["value"], g["form"]), (CAT_10K_FY25, 458000000, "10-K"))

    def test_absent_items_say_why(self):
        p = period(sig(self.gpn, "earnings_quality"), "2025-12-31")
        self.assertIsNone(p["inventory_growth_minus_revenue_growth"])
        self.assertEqual(p["missing"], {"inventory_growth_minus_revenue_growth": "NO_INVENTORY_TAGGED"})
        self.assertEqual(sig(self.gpn, "commitment_overhang")["status"], "NOT_REPORTED")

    def test_long_term_debt_minus_cash_is_named_and_defined(self):
        p = period(sig(self.gpn, "adjusted_earnings_gap"), "2025-12-31")
        self.assertEqual(p["long_term_debt_minus_cash"],
                         ev(p, "LongTermDebt")["value"]
                         - ev(p, "CashAndCashEquivalentsAtCarryingValue")["value"])
        self.assertIn("incl. current portion", p["long_term_debt_minus_cash_definition"])
        self.assertNotIn("net_debt", p)
        parts = {n["part"] for n in sig(self.gpn, "adjusted_earnings_gap")["not_computed"]}
        self.assertIn("marketable securities and short-term borrowings in net debt", parts)


class OnlyTenKValues(unittest.TestCase):
    """Review r1 blocker: a later 10-Q, 8-K or proxy comparative must never hide the 10-K value."""

    def test_real_later_comparatives_exist_and_do_not_hide_the_10k(self):
        later = [r for r in raw_rows("NVDA", "Assets")
                 if r["end"] == "2026-01-25" and r["form"] != "10-K" and r["filed"] <= AS_OF]
        self.assertTrue(later, "fixture must carry the 10-Q comparatives for this test to mean anything")
        p = period(sig(F.scan(load("NVDA"), AS_OF), "earnings_quality"), "2026-01-25")
        self.assertIsNotNone(p["accruals_ratio"])
        self.assertEqual(ev(p, "Assets", "2026-01-25")["form"], "10-K")
        cat_8k = [r for r in raw_rows("CAT", "Revenues")
                  if r["end"] == "2025-12-31" and r["form"] == "8-K"]
        self.assertTrue(cat_8k)
        self.assertEqual(ev(period(sig(F.scan(load("CAT"), AS_OF), "customer_financing"),
                                   "2025-12-31"), "Revenues")["form"], "10-K")

    def test_every_evidence_row_is_a_10k(self):
        for name in ("NVDA", "GPN", "CAT"):
            for s in F.scan(load(name), AS_OF)["signals"]:
                for p in s["periods"]:
                    self.assertTrue(all(e["form"] in F.ANNUAL_FORMS for e in p["evidence"]), name)

    def test_a_10q_with_a_different_value_never_wins(self):
        def bump_10q(raw):
            for r in raw["facts"]["us-gaap"]["InventoryNet"]["units"]["USD"]:
                if r["end"] == "2026-01-25" and r["form"] == "10-Q":
                    r["val"] = 1
        p = period(sig(F.scan(load("NVDA", bump_10q), AS_OF), "commitment_overhang"), "2026-01-25")
        self.assertEqual(p["over_inventory"], round(22700000000 / 21403000000, 4))


class Selection(unittest.TestCase):
    def test_quarter_length_period_is_never_an_annual_value(self):
        def quarter_only(raw):
            for r in raw["facts"]["us-gaap"]["DepreciationDepletionAndAmortization"]["units"]["USD"]:
                if r["end"] == "2026-01-25" and r.get("start") == "2025-01-27":
                    r.update(start="2025-10-27", val=1)
        p = period(sig(F.scan(load("NVDA", quarter_only), AS_OF), "depreciation_strain"),
                   "2026-01-25")
        da = next(e for e in p["evidence"] if e["concept"] != "PaymentsToAcquireProductiveAssets")
        self.assertEqual(da["concept"], "Depreciation")      # the next concept in the fallback list

    def test_instant_concept_ignores_duration_rows(self):
        def as_duration(raw):
            for r in raw["facts"]["us-gaap"]["InventoryNet"]["units"]["USD"]:
                if r["end"] == "2026-01-25":
                    r["start"] = "2025-01-27"
        p = period(sig(F.scan(load("NVDA", as_duration), AS_OF), "commitment_overhang"), "2026-01-25")
        self.assertIsNone(p["over_inventory"])
        self.assertEqual(p["missing"], {"over_inventory": "NO_INVENTORY_TAGGED"})

    def test_prior_year_must_be_about_one_year_earlier(self):
        def drop_fy25(raw):
            g = raw["facts"]["us-gaap"]
            for c in ("Revenues", "InventoryNet", "Assets"):
                g[c]["units"]["USD"] = [r for r in g[c]["units"]["USD"] if r["end"] != "2025-01-26"]
        p = period(sig(F.scan(load("NVDA", drop_fy25), AS_OF), "earnings_quality"), "2026-01-25")
        self.assertIsNone(p["inventory_growth_minus_revenue_growth"])
        self.assertEqual(p["missing"]["inventory_growth_minus_revenue_growth"], "NO_PRIOR_FISCAL_YEAR")
        self.assertEqual(p["missing"]["accruals_ratio"], "NO_PRIOR_FISCAL_YEAR")

    def test_non_positive_fcf_gives_a_reason_and_the_fcf(self):
        def big_capex(raw):
            for r in raw["facts"]["us-gaap"]["PaymentsToAcquireProductiveAssets"]["units"]["USD"]:
                if r["end"] == "2026-01-25" and r.get("start") == "2025-01-27":
                    r["val"] = 200000000000
        p = period(sig(F.scan(load("NVDA", big_capex), AS_OF), "earnings_quality"), "2026-01-25")
        self.assertEqual(p["fcf"], 102718000000 - 200000000000)
        self.assertIsNone(p["sbc_over_fcf"])
        self.assertEqual(p["missing"]["sbc_over_fcf"], "FCF_NOT_POSITIVE")


class TrendAndComparability(unittest.TestCase):
    def test_trend_table(self):
        cases = [([1, 2], "RISING"), ([2, 1], "FALLING"), ([1, 3, 1], "FLAT"), ([None, 1, 2], "RISING"),
                 ([1], "INSUFFICIENT_PERIODS"), ([None, None], "INSUFFICIENT_PERIODS"), ([], "INSUFFICIENT_PERIODS")]
        for values, want in cases:
            self.assertEqual(F.trend(values), want, values)
        out = F.scan(load("NVDA"), AS_OF)
        self.assertTrue(all(s["trend_basis"] == "first_vs_last_period" for s in out["signals"]))
        self.assertEqual(sig(out, "earnings_quality")["trend_of"], "accruals_ratio")
        self.assertEqual(sig(out, "earnings_quality")["trend"], "RISING")         # -0.0298 -> 0.109

    def test_only_series_feeding_the_trend_mark_it_not_comparable(self):
        def sbc_retag(raw):
            g = raw["facts"]["us-gaap"]
            rows = g["ShareBasedCompensation"]["units"]["USD"]
            g["ShareBasedCompensation"]["units"]["USD"] = [r for r in rows if r["end"] != "2026-01-25"]
        s = sig(F.scan(load("NVDA", sbc_retag), AS_OF), "earnings_quality")
        self.assertEqual(s["trend"], "RISING")               # SBC is not in the accruals trend

        def assets_retag(raw):
            g = raw["facts"]["us-gaap"]
            g["LiabilitiesAndStockholdersEquity"] = {"units": {"USD": [
                r for r in g["Assets"]["units"]["USD"] if r["end"] == "2026-01-25"]}}
            g["Assets"]["units"]["USD"] = [r for r in g["Assets"]["units"]["USD"]
                                           if r["end"] != "2026-01-25"]
        orig = F.ASSETS
        F.ASSETS = ("Assets", "LiabilitiesAndStockholdersEquity")
        try:
            s = sig(F.scan(load("NVDA", assets_retag), AS_OF), "earnings_quality")
        finally:
            F.ASSETS = orig
        self.assertEqual(s["trend"], "NOT_COMPARABLE_CONCEPT_CHANGED")

    def test_revenue_concept_change_is_flagged(self):
        def revenue_retag(raw):
            g = raw["facts"]["us-gaap"]
            moved = [r for r in g["Revenues"]["units"]["USD"] if r["end"] == "2026-01-25"]
            g["Revenues"]["units"]["USD"] = [r for r in g["Revenues"]["units"]["USD"]
                                             if r["end"] != "2026-01-25"]
            g.setdefault("RevenueFromContractWithCustomerExcludingAssessedTax",
                         {"units": {"USD": []}})["units"]["USD"] += moved
        s = sig(F.scan(load("NVDA", revenue_retag), AS_OF), "commitment_overhang")
        self.assertIn("Revenues -> RevenueFromContractWithCustomerExcludingAssessedTax",
                      s["concept_changes"])


class Contract(unittest.TestCase):
    def test_exact_keys_so_no_aggregate_can_be_added(self):
        for name in ("NVDA", "GPN", "CAT"):
            out = F.scan(load(name), AS_OF)
            self.assertEqual(set(out), F.SCAN_KEYS, name)
            for s in out["signals"]:
                self.assertLessEqual(set(s), F.SIGNAL_KEYS, (name, s["signal"]))
            self.assertIs(out["trade_authorized"], False)

    def test_seven_signals_each_with_method_and_benign_explanation(self):
        out = F.scan(load("NVDA"), AS_OF)
        self.assertEqual([s["signal"] for s in out["signals"]], list(F.SIGNAL_IDS))
        self.assertEqual(len(F.SIGNAL_IDS), 7)
        for s in out["signals"]:
            self.assertTrue(s["benign_explanation"], s["signal"])
            self.assertTrue(s["method"]["post"].startswith("https://michaeljburry.substack.com/p/"))
            for p in s["periods"]:
                self.assertTrue(p["evidence"], (s["signal"], p["fiscal_year_end"]))
                for e in p["evidence"]:
                    self.assertTrue(e["accession"] and e["filed"] <= AS_OF)

    def test_parts_not_in_company_facts_are_named_not_estimated(self):
        out = F.scan(load("NVDA"), AS_OF)
        self.assertEqual(sig(out, "disclosure_change")["status"], "NOT_FROM_COMPANY_FACTS")
        self.assertEqual(sig(out, "narrative_premium")["status"], "NEEDS_PRICE_INPUT")
        reasons = {n["reason"] for n in sig(out, "adjusted_earnings_gap")["not_computed"]}
        self.assertTrue({"8K_EXHIBIT_99_NOT_IN_COMPANY_FACTS", "NEEDS_PRICE_INPUT"} <= reasons)
        self.assertEqual(sig(out, "customer_financing")["status"], "NOT_REPORTED")
        self.assertIn("guarantees and commitments notes", sig(out, "customer_financing")["note"])


class PointInTime(unittest.TestCase):
    def test_a_10k_filed_after_as_of_is_invisible(self):
        before = F.scan(load("NVDA"), "2026-02-24")              # FY26 10-K filed 2026-02-25
        after = F.scan(load("NVDA"), "2026-02-25")
        self.assertNotIn("2026-01-25", before["fiscal_years"])
        self.assertEqual(after["fiscal_years"][-1], "2026-01-25")
        for s in before["signals"]:
            for p in s["periods"]:
                self.assertTrue(all(e["filed"] <= "2026-02-24" for e in p["evidence"]))

    def test_mid_year_scan_keeps_the_latest_10k_after_10qs_are_filed(self):
        out = F.scan(load("NVDA"), "2026-09-01")               # two 10-Qs filed since the 10-K
        p = period(sig(out, "earnings_quality"), "2026-01-25")
        self.assertIsNotNone(p["accruals_ratio"])
        self.assertIsNotNone(p["dso_days_year_end"])

    def test_restatement_between_10ks_is_flagged_and_listed(self):
        def restate(raw):
            rows = raw["facts"]["us-gaap"]["NetIncomeLoss"]["units"]["USD"]
            for r in rows:
                if r["end"] == "2022-12-31" and r["form"] == "10-K" and r["filed"] == "2025-02-14":
                    r["val"] += 1000
        s = sig(F.scan(load("GPN", restate), AS_OF), "adjusted_earnings_gap")
        ni = ev(period(s, "2022-12-31"), "NetIncomeLoss")
        self.assertTrue(ni["restated"])
        self.assertEqual(ni["value"], 111493000 + 1000)
        self.assertIn("2022-12-31", s["restated_periods"])
        clean = ev(period(sig(F.scan(load("GPN"), AS_OF), "adjusted_earnings_gap"), "2022-12-31"),
                   "NetIncomeLoss")
        self.assertFalse(clean["restated"])

    def test_10q_value_differences_are_not_restatements(self):
        def q_diff(raw):
            for r in raw["facts"]["us-gaap"]["NetIncomeLoss"]["units"]["USD"]:
                if r["end"] == "2022-12-31" and r["form"] != "10-K":
                    r["val"] += 5
        ni = ev(period(sig(F.scan(load("GPN", q_diff), AS_OF), "adjusted_earnings_gap"),
                       "2022-12-31"), "NetIncomeLoss")
        self.assertFalse(ni["restated"])


class FailClosed(unittest.TestCase):
    def test_blocked_provider_gives_data_unavailable_per_signal(self):
        out = F.scan(X.XbrlResult(status="BLOCKED", reason="FORBIDDEN", cik="0001045810"), AS_OF)
        self.assertEqual(set(out), F.SCAN_KEYS)
        self.assertEqual(len(out["signals"]), 7)
        self.assertTrue(all(s["status"] == "DATA_UNAVAILABLE" and not s["periods"]
                            for s in out["signals"]))
        self.assertIn("FORBIDDEN", out["signals"][0]["note"])
        self.assertIs(out["trade_authorized"], False)

    def test_stale_data_carries_its_status(self):
        r = load("GPN")
        stale = X.XbrlResult(status="STALE", reason="RATE_LIMITED", cik=r.cik, entity=r.entity,
                             fetched_at="2026-12-01T00:00:00+00:00", payload=r.payload)
        out = F.scan(stale, "2026-12-07")
        self.assertEqual((out["data_status"], out["data_reason"]), ("STALE", "RATE_LIMITED"))
        self.assertEqual(out["data_fetched_at"], "2026-12-01T00:00:00+00:00")

    def test_bad_years_and_bad_as_of_raise(self):
        for bad in (0, 11, True, 2.0):
            with self.assertRaises(ValueError):
                F.scan(load("GPN"), AS_OF, years=bad)
        for bad in ("12/01/2026", None, "2026-13-01"):
            with self.assertRaises(ValueError):
                F.scan(load("GPN"), bad)

    def test_company_tagging_no_f1_concept(self):
        def strip(raw):
            g = raw["facts"]["us-gaap"]
            raw["facts"]["us-gaap"] = {"OtherConcept": g["NetIncomeLoss"]}
        out = F.scan(load("GPN", strip), AS_OF)
        self.assertEqual(out["fiscal_years"], [])
        self.assertTrue(all(not s["periods"] for s in out["signals"]))


class ReviewRound2(unittest.TestCase):
    def test_amended_10k_wins_and_is_flagged(self):
        def amend(raw):
            rows = raw["facts"]["us-gaap"]["DepreciationDepletionAndAmortization"]["units"]["USD"]
            r = next(r for r in rows if r["end"] == "2026-01-25" and r["form"] == "10-K"
                     and r.get("start") == "2025-01-27")
            rows.append(dict(r, form="10-K/A", val=3000000000, accn="0001045810-26-900001",
                             filed="2026-04-01"))
        p = period(sig(F.scan(load("NVDA", amend), AS_OF), "depreciation_strain"), "2026-01-25")
        da = ev(p, "DepreciationDepletionAndAmortization")
        self.assertEqual((da["form"], da["value"], da["restated"]), ("10-K/A", 3000000000, True))
        self.assertEqual(p["capex_over_da"], round(6042000000 / 3000000000, 4))

    def test_customer_financing_trend_sees_a_revenue_concept_change(self):
        def revenue_retag(raw):
            g = raw["facts"]["us-gaap"]
            moved = [r for r in g["Revenues"]["units"]["USD"] if r["end"] == "2025-12-31"]
            g["Revenues"]["units"]["USD"] = [r for r in g["Revenues"]["units"]["USD"]
                                             if r["end"] != "2025-12-31"]
            g["SalesRevenueNet"] = {"units": {"USD": moved}}
        s = sig(F.scan(load("CAT", revenue_retag), AS_OF), "customer_financing")
        self.assertEqual(s["trend"], "NOT_COMPARABLE_CONCEPT_CHANGED")
        self.assertIn("Revenues -> SalesRevenueNet", s["concept_changes"])

    def test_noncurrent_debt_is_never_mixed_in(self):
        self.assertEqual(F.DEBT, ("LongTermDebt",))

        def only_noncurrent(raw):
            g = raw["facts"]["us-gaap"]
            fy = [r for r in g["LongTermDebt"]["units"]["USD"] if r["end"] == "2025-12-31"]
            g["LongTermDebt"]["units"]["USD"] = [r for r in g["LongTermDebt"]["units"]["USD"]
                                                 if r["end"] != "2025-12-31"]
            g["LongTermDebtNoncurrent"] = {"units": {"USD": fy}}
        p = period(sig(F.scan(load("GPN", only_noncurrent), AS_OF), "adjusted_earnings_gap"),
                   "2025-12-31")
        self.assertIsNone(p["long_term_debt_minus_cash"])
        self.assertEqual(p["missing"]["long_term_debt_minus_cash"], "NO_LONG_TERM_DEBT_TAGGED")

    def test_untagged_net_income_is_explained_not_substituted(self):
        out = F.scan(load("CAT"), AS_OF)
        for sid in ("earnings_quality", "adjusted_earnings_gap"):
            s = sig(out, sid)
            self.assertEqual((s["status"], s["periods"]), ("NOT_REPORTED", []), sid)
            self.assertIn("NetIncomeLoss not tagged in 10-K filings", s["note"])
            self.assertIn("Nothing is substituted", s["note"])


if __name__ == "__main__":
    unittest.main()
