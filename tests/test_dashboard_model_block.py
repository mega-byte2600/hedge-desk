"""E5b (ADR-0009): the reference model block on the premium panel and the Desk call.

Renders the real functions on fixtures (no network) and asserts content, labels and table
structure, not status codes (docs/ENGINEERING_LESSONS.md 2 and 8).
"""
import importlib.util
import math
import random
import re
import unittest
from pathlib import Path

from hedge_desk.options.candidate_model import CAVEAT, model_reference
from hedge_desk.premium_score import rank_chain_income

_spec = importlib.util.spec_from_file_location(
    "bpd_e5b", Path(__file__).resolve().parents[1] / "scripts" / "build_plotly_dashboard.py")
bpd = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(bpd)


def _s(cid, dte, credit, max_loss, iv):
    return {"contract_id": cid, "days_to_expiration": dte, "net_credit": str(credit),
            "maximum_loss": str(max_loss), "short_leg_iv": str(iv), "return_on_risk": "0.5",
            "gate_decision": "INDETERMINATE", "gate_reasons": ["MISSING_REAL_RISK_INPUT"],
            "break_even": "689.4"}


def _closes(n=1000, seed=4, sigma=0.18):
    rng = random.Random(seed)
    out = [737.5]
    for _ in range(n):
        out.append(out[-1] * math.exp(rng.gauss(-0.5 * sigma ** 2 / 252, sigma / math.sqrt(252))))
    return out


def _chain():
    put = _s("SPY261224P00690000--SPY261224P00685000", 36, 60, 440, 0.26)
    call = _s("SPY261224C00760000--SPY261224C00765000", 36, 50, 450, 0.15)
    return {"symbol": "SPY", "underlying_bid": "737", "underlying_ask": "738",
            "gate_demo_account_equity": 100000, "income_structures": [put, call]}


def _report(closes=None):
    chain = rank_chain_income(_chain(), 0.15, 0.038, 0.012, 0.17, closes)
    chain["gated_income_structures"] = chain["income_structures"]
    chain["ranking"] = dict(chain.get("ranking") or {}, by="premium_score",
                            realized_vol_21d_annual=0.15, rate=0.038, dividend_yield=0.012)
    return {"generated_at": "2026-12-04T04:55:16+00:00", "eod_batch_status": "READY_FOR_RESEARCH",
            "data_freshness": {"is_current": True, "as_of": "2026-12-03"},
            "vix_regime": {"regime": "NORMAL", "last_close": "17.0"},
            "chain_income": {"SPY": chain}}


def _cells_per_row(table_html):
    head = len(re.findall(r"<th scope='col'>", table_html.split("</thead>")[0]))
    body = table_html.split("<tbody>")[1].split("</tbody>")[0]
    rows = [r for r in body.split("</tr>") if "<td" in r]
    return head, [len(re.findall(r"<td[ >]", r)) for r in rows]


class ModelCell(unittest.TestCase):
    def test_full_put_block_shows_every_part(self):
        m = model_reference(737.5, 690.0, False, 36, 0.26, 0.038, 0.012, realized_vol_annual=0.15,
                            closes=_closes(), atm_iv_benchmark=0.17)
        cell = bpd.model_reference_cell(m)
        g = m["greeks"]
        self.assertIn(f"Θ {g['theta_per_day_usd']:+.2f} $/day", cell)
        self.assertIn(f"Δ {g['delta_shares']:+.1f} sh", cell)
        self.assertIn(f"Γ {g['gamma_shares_per_dollar']:+.3f} sh/$", cell)
        self.assertIn(f"Early-exercise boundary ${m['assignment']['exercise_boundary_today']}", cell)
        self.assertIn(f"IV/RV short leg {m['iv_vs_realized']['short_leg_iv_over_rv']}", cell)
        self.assertIn(f"ATM {m['iv_vs_realized']['atm_iv_over_rv']}", cell)
        self.assertIn("Tail check:", cell)
        self.assertEqual("†" in cell, m["model_risk"]["verdict"] in ("UNDERSTATES", "OVERSTATES"))

    def test_ratio_carries_the_caveat_marker_and_caps(self):
        m = {"reason": "OK", "greeks": {"reason": "IV_UNAVAILABLE"},
             "assignment": {"reason": "IV_UNAVAILABLE"}, "iv_vs_realized": {"reason": "X"},
             "model_risk": {"reason": "OK", "verdict": "UNDERSTATES", "ratio": 250.0,
                            "plain": "<script>x</script>"}}
        cell = bpd.model_reference_cell(m)
        self.assertIn("history >×100 model†", cell)
        self.assertNotIn("<script>", cell)
        m["model_risk"].update(ratio=3.04)
        self.assertIn("history ×3.0 model†", bpd.model_reference_cell(m))
        m["model_risk"].update(ratio=None)                     # below the model floor: still †
        self.assertIn("understates this move†", bpd.model_reference_cell(m))
        m["model_risk"].update(ratio=float("nan"))
        self.assertIn("history — model†", bpd.model_reference_cell(m))
        m["model_risk"].update(verdict="CONSISTENT", ratio=None)
        cell = bpd.model_reference_cell(m)
        self.assertIn("no clear difference from const-vol model", cell)
        self.assertNotIn("†", cell)

    def test_missing_parts_say_why(self):
        self.assertEqual(bpd.model_reference_cell(None), "—")
        self.assertIn("MODEL_ERROR", bpd.model_reference_cell({"reason": "MODEL_ERROR"}))
        self.assertNotIn("<img", bpd.model_reference_cell({"reason": "<img onerror=x>"}))
        short = model_reference(737.5, 690.0, False, 36, 0.26, 0.038, 0.012, closes=_closes(300))
        self.assertIn(f"needs {short['model_risk']['returns_required']} daily returns, 300 available",
                      bpd.model_reference_cell(short))
        call = model_reference(737.5, 760.0, True, 36, 0.15, 0.038, 0.012)
        self.assertNotIn("Assignment", bpd.model_reference_cell(call))   # calls: not modelled


    def test_malformed_blocks_never_raise(self):
        ok = {"reason": "OK"}
        bad = [dict(ok, greeks={"reason": "OK"}),                                   # missing keys
               dict(ok, greeks={"reason": "OK", "theta_per_day_usd": "x", "delta_shares": 1,
                                "gamma_shares_per_dollar": 1, "vega_per_vol_point_usd": 1}),
               dict(ok, greeks={"reason": "OK", "theta_per_day_usd": None}),
               dict(ok, assignment={"reason": "OK"}),
               dict(ok, iv_vs_realized={"reason": "OK", "ratio": 1.2}),             # first E5a shape
               dict(ok, greeks="not a dict", model_risk=["x"])]
        for m in bad:
            cell = bpd.model_reference_cell(m)
            self.assertIsInstance(cell, str)
        self.assertIn("model display unavailable", bpd.model_reference_cell(bad[0]))
        self.assertIn("Greeks: unavailable", bpd.model_reference_cell(bad[-1]))


class DeskCallAndPanel(unittest.TestCase):
    def test_desk_call_shows_model_column_and_caveat(self):
        html = bpd.desk_call_block(_report(_closes()))
        self.assertIn("<th scope='col'>Model, short leg only (ref, delayed)</th>", html)
        self.assertIn("data-hook='model-ref-caveat'", html)
        self.assertIn(bpd.esc(CAVEAT), html)
        self.assertIn("long leg offsets part of these Greeks", html)
        self.assertIn("Early-exercise boundary", html)
        self.assertIn("Tail check:", html)
        # The existing locked C3 copy is untouched.
        self.assertIn("data-hook='dc-prob-delayed-reference'", html)
        head, cells = _cells_per_row(html)
        self.assertTrue(cells)
        self.assertTrue(all(c == head for c in cells), (head, cells))

    def test_premium_panel_shows_model_column_after_render_rescore(self):
        # The panel re-ranks without closes; the nightly tail check must survive it.
        html = bpd.premium_candidates_panel(_report(_closes())["chain_income"], None, 0.17)
        self.assertIn("<th scope='col'>Model, short leg only (ref, delayed)</th>", html)
        self.assertIn("data-hook='model-ref-caveat'", html)
        self.assertIn("Tail check:", html)
        self.assertNotIn("Tail check: needs", html)
        table = html[html.index("<table><caption>"):]
        head, cells = _cells_per_row(table)
        self.assertTrue(cells)
        self.assertTrue(all(c == head for c in cells), (head, cells))

    def test_old_report_without_the_block_renders(self):
        report = _report()
        for row in report["chain_income"]["SPY"]["income_structures"]:
            row.pop("model", None)
        report["chain_income"]["SPY"]["ranking"]["by"] = "return_on_risk"
        html = bpd.desk_call_block(report)
        self.assertIn("<th scope='col'>Model, short leg only (ref, delayed)</th>", html)
        head, cells = _cells_per_row(html)
        self.assertTrue(cells and all(c == head for c in cells), (head, cells))
        self.assertIn("<td>—</td></tr>", html)


if __name__ == "__main__":
    unittest.main()
