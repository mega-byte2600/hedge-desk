"""F1 (ADR-0010): Desk 5 forensic signals on real, dated SEC filings. Hermetic.

Fixtures are trimmed SEC EDGAR company-facts excerpts (public domain) for NVIDIA (CIK 1045810) and
Global Payments (CIK 1123360). Reference values below are copied by hand from those filings'
XBRL rows (accession numbers given), then divided by hand: they do not come from the module.
"""
import copy
import json
import unittest
from pathlib import Path

from hedge_desk import forensic_signals as F
from hedge_desk.data import sec_xbrl as X

FIX = Path(__file__).resolve().parent / "fixtures" / "sec"
NVDA_10K_FY26 = "0001045810-26-000021"      # filed 2026-02-25
GPN_10K_FY25 = "0001123360-26-000008"       # filed 2026-02-20
FORBIDDEN_KEYS = {"score", "composite", "composite_score", "rank", "ranking", "probability",
                  "price_target", "target_price", "short_score"}


def load(name, mutate=None):
    raw = json.loads((FIX / f"{name}-companyfacts-f1-excerpt.json").read_text())
    if mutate:
        mutate(raw)
    clean, _, reason = X.validate(raw)
    assert reason == "OK", reason
    return X.XbrlResult(status="LIVE", reason="OK", cik=str(raw["cik"]), entity=raw["entityName"],
                        fetched_at="2026-12-07T00:00:00+00:00", payload=clean)


def sig(out, sid):
    return next(s for s in out["signals"] if s["signal"] == sid)


def period(s, end):
    return next(p for p in s["periods"] if p["fiscal_year_end"] == end)


def walk_keys(obj):
    if isinstance(obj, dict):
        for k, v in obj.items():
            yield k
            yield from walk_keys(v)
    elif isinstance(obj, list):
        for v in obj:
            yield from walk_keys(v)


class RealFilingReferenceCases(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.nvda = F.scan(load("NVDA"), "2026-12-01")
        cls.gpn = F.scan(load("GPN"), "2026-12-01")

    def test_nvda_depreciation_strain_fy26(self):
        p = period(sig(self.nvda, "depreciation_strain"), "2026-01-25")
        self.assertEqual(p["capex_over_da"], round(6042000000 / 2843000000, 4))   # 2.1252
        ev = {e["concept"]: e for e in p["evidence"]}
        self.assertEqual(ev["PaymentsToAcquireProductiveAssets"]["accession"], NVDA_10K_FY26)
        self.assertEqual(ev["DepreciationDepletionAndAmortization"]["value"], 2843000000)
        self.assertEqual(ev["DepreciationDepletionAndAmortization"]["filed"], "2026-02-25")
        self.assertEqual(ev["DepreciationDepletionAndAmortization"]["period_start"], "2025-01-27")

    def test_nvda_accruals_ratio_fy26_uses_average_assets(self):
        p = period(sig(self.nvda, "earnings_quality"), "2026-01-25")
        expected = (120067000000 - 102718000000) / ((206803000000 + 111601000000) / 2)
        self.assertEqual(p["accruals_ratio"], round(expected, 4))                  # 0.109
        self.assertIn(NVDA_10K_FY26, {e["accession"] for e in p["evidence"]})

    def test_nvda_commitments_flag_the_concept_change(self):
        s = sig(self.nvda, "commitment_overhang")
        p = period(s, "2026-01-25")
        self.assertEqual(p["over_revenue"], round(22700000000 / 215938000000, 4))   # 0.1051
        self.assertEqual(period(s, "2024-01-28")["evidence"][0]["concept"], "PurchaseObligation")
        self.assertEqual(s["concept_changes"],
                         ["PurchaseObligation -> "
                          "UnrecordedUnconditionalPurchaseObligationBalanceSheetAmount"])
        self.assertEqual(s["trend"], "NOT_COMPARABLE_CONCEPT_CHANGED")

    def test_gpn_depreciation_and_dso_fy25(self):
        self.assertEqual(period(sig(self.gpn, "depreciation_strain"), "2025-12-31")["capex_over_da"],
                         round(617769000 / 1229208000, 4))                          # 0.5026
        p = period(sig(self.gpn, "earnings_quality"), "2025-12-31")
        self.assertEqual(p["dso_days_year_end"], round(784174000 / 7705878000 * 365, 1))  # 37.1
        rev = next(e for e in p["evidence"]
                   if e["concept"] == "RevenueFromContractWithCustomerExcludingAssessedTax")
        self.assertEqual(rev["accession"], GPN_10K_FY25)

    def test_gpn_has_no_inventory_and_says_so(self):
        p = period(sig(self.gpn, "earnings_quality"), "2025-12-31")
        self.assertIsNone(p["inventory_growth_minus_revenue_growth"])
        self.assertEqual(sig(self.gpn, "commitment_overhang")["status"], "NOT_REPORTED")

    def test_net_debt_is_debt_minus_cash_from_the_same_filing_year(self):
        p = period(sig(self.gpn, "adjusted_earnings_gap"), "2025-12-31")
        ev = {e["concept"]: e["value"] for e in p["evidence"]}
        self.assertEqual(p["net_debt"], ev["LongTermDebt"] - ev["CashAndCashEquivalentsAtCarryingValue"])
        self.assertFalse(p["gaap_net_loss"])


class Contract(unittest.TestCase):
    def test_seven_signals_each_with_method_and_benign_explanation(self):
        out = F.scan(load("NVDA"), "2026-12-01")
        self.assertEqual([s["signal"] for s in out["signals"]], list(F.SIGNAL_IDS))
        self.assertEqual(len(F.SIGNAL_IDS), 7)
        for s in out["signals"]:
            self.assertTrue(s["benign_explanation"], s["signal"])
            self.assertTrue(s["method"]["post"].startswith("https://michaeljburry.substack.com/p/"))
            for p in s["periods"]:
                self.assertTrue(p["evidence"], (s["signal"], p["fiscal_year_end"]))
                for e in p["evidence"]:
                    self.assertTrue(e["accession"] and e["filed"] <= "2026-12-01")

    def test_no_composite_score_rank_or_probability_anywhere(self):
        for name in ("NVDA", "GPN"):
            out = F.scan(load(name), "2026-12-01")
            self.assertFalse(FORBIDDEN_KEYS & set(walk_keys(out)), name)
            self.assertIs(out["trade_authorized"], False)

    def test_parts_not_in_company_facts_are_named_not_estimated(self):
        out = F.scan(load("NVDA"), "2026-12-01")
        self.assertEqual(sig(out, "disclosure_change")["status"], "NOT_FROM_COMPANY_FACTS")
        self.assertEqual(sig(out, "narrative_premium")["status"], "NEEDS_PRICE_INPUT")
        reasons = {n["reason"] for n in sig(out, "adjusted_earnings_gap")["not_computed"]}
        self.assertEqual(reasons, {"8K_EXHIBIT_99_NOT_IN_COMPANY_FACTS", "NEEDS_PRICE_INPUT"})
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

    def test_restatement_is_flagged_in_evidence(self):
        def restate(raw):
            rows = raw["facts"]["us-gaap"]["NetIncomeLoss"]["units"]["USD"]
            orig = next(r for r in rows if r["end"] == "2022-12-31" and r["filed"] == "2023-02-17")
            later = next(r for r in rows if r["end"] == "2022-12-31" and r["filed"] == "2025-02-14")
            later["val"] = orig["val"] + 1000
        p = period(sig(F.scan(load("GPN", restate), "2026-12-01", years=4), "adjusted_earnings_gap"),
                   "2022-12-31")
        ni = next(e for e in p["evidence"] if e["concept"] == "NetIncomeLoss")
        self.assertTrue(ni["restated"])
        self.assertEqual(ni["value"], 111493000 + 1000)
        clean = period(sig(F.scan(load("GPN"), "2026-12-01"), "adjusted_earnings_gap"), "2022-12-31")
        self.assertFalse(next(e for e in clean["evidence"] if e["concept"] == "NetIncomeLoss")["restated"])

    def test_quarter_length_period_is_never_an_annual_value(self):
        # Only a quarter-length D&A row remains for FY26 in the preferred concept: it must be
        # skipped, and the next concept in the fallback list ("Depreciation") used instead.
        def quarter_only(raw):
            rows = raw["facts"]["us-gaap"]["DepreciationDepletionAndAmortization"]["units"]["USD"]
            fy = next(r for r in rows if r["end"] == "2026-01-25" and r.get("start") == "2025-01-27")
            fy.update(start="2025-10-27", val=1, accn="0000000000-26-999999")
        p = period(sig(F.scan(load("NVDA", quarter_only), "2026-12-01"), "depreciation_strain"),
                   "2026-01-25")
        da = next(e for e in p["evidence"] if e["concept"] != "PaymentsToAcquireProductiveAssets")
        self.assertEqual(da["concept"], "Depreciation")
        self.assertNotEqual(da["accession"], "0000000000-26-999999")

    def test_only_10k_rows_are_annual_values(self):
        # A 10-Q row with a year-long period that sorts first must not be taken as the annual.
        def add_10q(raw):
            rows = raw["facts"]["us-gaap"]["DepreciationDepletionAndAmortization"]["units"]["USD"]
            q = copy.deepcopy(next(r for r in rows if r["end"] == "2026-01-25"))
            q.update(start="2025-01-26", val=1, form="10-Q", accn="0000000000-25-888888",
                     filed="2025-11-19")
            rows.append(q)
        p = period(sig(F.scan(load("NVDA", add_10q), "2026-12-01"), "depreciation_strain"),
                   "2026-01-25")
        self.assertEqual(p["capex_over_da"], round(6042000000 / 2843000000, 4))


class FailClosed(unittest.TestCase):
    def test_blocked_provider_gives_data_unavailable_per_signal(self):
        r = X.XbrlResult(status="BLOCKED", reason="FORBIDDEN", cik="0001045810")
        out = F.scan(r, "2026-12-01")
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
                F.scan(load("GPN"), "2026-12-01", years=bad)
        with self.assertRaises(ValueError):
            F.scan(load("GPN"), "12/01/2026")

    def test_empty_company_reports_not_reported(self):
        def strip(raw):                       # a company that tags none of the F1 concepts
            g = raw["facts"]["us-gaap"]
            raw["facts"]["us-gaap"] = {"OtherConcept": g["NetIncomeLoss"]}
        out = F.scan(load("GPN", strip), "2026-12-01")
        self.assertEqual(out["fiscal_years"], [])
        self.assertTrue(all(s["status"] in ("NOT_REPORTED", "NOT_FROM_COMPANY_FACTS",
                                            "NEEDS_PRICE_INPUT", "PARTIAL")
                            and not s["periods"] for s in out["signals"]))


if __name__ == "__main__":
    unittest.main()
