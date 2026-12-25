"""Deterministic tests for the nightly orchestrator (no network)."""

import hashlib
import json
import os
import tempfile
import unittest
from datetime import datetime, timezone
from pathlib import Path
from unittest.mock import patch

from hedge_desk.nightly import NIGHTLY_VERSION, run_nightly


class _FixedClock(datetime):
    """datetime whose now() returns a fixed evening-batch instant.

    Sat 2026-09-19 04:54 UTC = Fri 2026-09-18 23:54 ET = Fri 20:54 PT,
    with the fake fixtures' last bar on Fri 2026-09-18.
    """

    FIXED = datetime(2026, 9, 19, 4, 54, tzinfo=timezone.utc)

    @classmethod
    def now(cls, tz=None):
        return cls.FIXED if tz is None else cls.FIXED.astimezone(tz)


def _fake_market_context():
    return {
        "schema_version": "hedge-desk-market-context-1.0.0",
        "status": "LIVE",
        "live_sources": 5,
        "blocked_sources": 0,
        "unconfigured_sources": 0,
        "sources": {
            "nyfed-markets": {"status": "LIVE", "observation_count": 5},
            "treasury-fiscaldata": {"status": "LIVE", "observation_count": 1},
            "cftc-cot": {"status": "LIVE", "observation_count": 1},
            "eia-open-data": {"status": "LIVE", "observation_count": 1},
            "finra": {"status": "LIVE", "observation_count": 1},
        },
        "trade_authorized": False,
    }


def _fake_chain_transport(url):
    import json

    payload = {
        "data": {
            "symbol": "SPY",
            "current_price": "760.00",
            "bid": "760.00",
            "ask": "760.00",
            "options": [
                {
                    "option": "SPY261023C00764000",
                    "bid": 2.0,
                    "ask": 2.2,
                    "bid_size": 25,
                    "ask_size": 30,
                    "open_interest": 500,
                    "volume": 200,
                },
                {
                    "option": "SPY261023P00756000",
                    "bid": 2.5,
                    "ask": 2.7,
                    "bid_size": 25,
                    "ask_size": 30,
                    "open_interest": 500,
                    "volume": 200,
                },
            ],
        }
    }
    return 200, json.dumps(payload).encode("utf-8")


def _fake_transport(url):
    symbol = url.split("chart/")[1].split("?")[0]
    payload = {
        "chart": {
            "result": [
                {
                    "meta": {"symbol": symbol},
                    "timestamp": [1789761600 - 86400, 1789761600],
                    "indicators": {
                        "quote": [
                            {
                                "open": [100.0, 101.5],
                                "high": [102.0, 103.0],
                                "low": [99.0, 100.5],
                                "close": [101.0, 102.25],
                                "volume": [1000, 1200],
                            }
                        ]
                    },
                }
            ]
        }
    }
    return 200, json.dumps(payload).encode("utf-8")


def _fake_rates_transport(url):
    series = url.split("id=")[1].split("&")[0]
    values = {"DFF": "3.88", "DGS2": "4.67", "DGS10": "4.94"}
    v = values.get(series, "1.0")
    return 200, f"observation_date,{series}\n2026-09-17,{v}\n".encode("utf-8")


def _fake_vix_transport(url):
    import json
    ts = 1789761600
    payload = {
        "chart": {"result": [{
            "meta": {"symbol": "^VIX"},
            "timestamp": [ts],
            "indicators": {"quote": [{
                "open": [14.5], "high": [15.0], "low": [14.4],
                "close": [14.81], "volume": [1000000],
            }]},
        }]}
    }
    return 200, json.dumps(payload).encode("utf-8")


def _offline_transport(url):
    """Hermetic stand-in for providers a test does not exercise: fail closed
    (the provider reports BLOCKED) instead of reaching the live network."""
    return 503, b""


def _fake_csp_transport(url):
    import json
    from datetime import timedelta
    # Relative to the fixed batch instant, never the wall clock (deterministic).
    exp = (_FixedClock.FIXED + timedelta(days=38)).strftime("%y%m%d")
    payload = {
        "data": {
            "symbol": "AAPL", "current_price": "36.00", "bid": "36.00", "ask": "36.10",
            "options": [
                {"option": f"AAPL{exp}P00032000", "bid": 0.41, "ask": 0.45,
                 "bid_size": 25, "ask_size": 30, "open_interest": 500, "volume": 200},
            ],
        }
    }
    return 200, json.dumps(payload).encode("utf-8")


class NightlyTests(unittest.TestCase):
    def setUp(self):
        self._old_cache = os.environ.get("HEDGE_DESK_CACHE_DIR")
        os.environ["HEDGE_DESK_CACHE_DIR"] = "off"

    def tearDown(self):
        if self._old_cache is None:
            os.environ.pop("HEDGE_DESK_CACHE_DIR", None)
        else:
            os.environ["HEDGE_DESK_CACHE_DIR"] = self._old_cache

    def _run(self, tmp):
        with patch("hedge_desk.nightly.datetime", _FixedClock), \
                patch("hedge_desk.nightly.build_market_context", side_effect=_fake_market_context):
            return run_nightly(
                ["AAPL"], artifacts_dir=tmp, transport=_fake_transport,
                chain_transport=_fake_chain_transport, csp_transport=_fake_csp_transport,
                rates_transport=_fake_rates_transport,
                vix_transport=_fake_vix_transport, macro_transport=_fake_rates_transport,
                oil_transport=_offline_transport,
            )

    def test_run_nightly_writes_content_addressed_report(self):
        with tempfile.TemporaryDirectory() as tmp:
            report = self._run(tmp)
            self.assertEqual(report["schema_version"], NIGHTLY_VERSION)
            # Paper Outcome Ledger is summarized and written inside the run's artifacts dir.
            self.assertIn("premium_ledger", report)
            self.assertNotEqual(report["premium_ledger"].get("status"), "LEDGER_UNAVAILABLE")
            self.assertFalse(report["premium_ledger"].get("trade_authorized", False))
            self.assertEqual(report["mode"], "REAL_EOD_NIGHTLY")
            self.assertEqual(len(report["report_sha256"]), 64)
            self.assertIn("report_path", report)
            path = Path(report["report_path"])
            self.assertTrue(path.exists())
            blob = json.dumps(report).lower()
            for banned in ("token", "password", "secret", "oauth", "apikey"):
                self.assertNotIn(banned, blob)
            self.assertTrue(
                all(not c["trade_authorized"] for c in report["candidates"])
            )
            self.assertGreaterEqual(len(report["candidates"]), 1,
                                    "nightly produced no equity candidates")
            self.assertTrue(report["candidates"][0]["symbol"],
                            "candidate missing symbol")
            csp = report["cash_secured_put_scan"]
            self.assertTrue(any(v.get("fits_gp_rules") for v in csp.values()),
                            "no cash-secured-put candidate fits the GP wheel")
            self.assertEqual(report["vix_regime"]["mode"], "REAL_VIX")
            self.assertIn("macro_environment", report)
            self.assertIn("data_freshness", report)
            self.assertIsInstance(report["data_freshness"]["is_current"], bool)
            self.assertEqual(report["market_context"]["status"], "LIVE")
            self.assertEqual(report["market_context"]["live_sources"], 5)

    def test_closes_reach_the_model_block(self):
        """E5 review: the nightly must pass the closes it already fetched into the ranking."""
        import hedge_desk.premium_score as ps
        seen = []
        real = ps.rank_chain_income

        def spy(*args, **kwargs):
            seen.append(args[5] if len(args) > 5 else kwargs.get("closes"))
            return real(*args, **kwargs)

        with tempfile.TemporaryDirectory() as tmp, patch.object(ps, "rank_chain_income", spy):
            self._run(tmp)
        self.assertTrue(seen, "rank_chain_income was not called")
        self.assertTrue(seen[0] and all(isinstance(c, float) for c in seen[0]), seen[0])

    def test_report_is_verifiable(self):
        with tempfile.TemporaryDirectory() as tmp:
            report = self._run(tmp)
            body = {
                k: v
                for k, v in report.items()
                if k not in ("report_sha256", "report_path", "latest_path")
            }
            expected = hashlib.sha256(
                json.dumps(body, sort_keys=True, separators=(",", ":")).encode("utf-8")
            ).hexdigest()
            self.assertEqual(report["report_sha256"], expected)

    def test_report_uses_market_trading_day(self):
        # Regression: with the UTC date as the cutoff, a Fri 20:54 PT batch
        # expected Saturday's close and failed closed on Friday's bars.
        # The fake fixtures' last bar is Fri 2026-09-18; the fixed clock is
        # that Friday's 20:54 PT batch instant.
        with tempfile.TemporaryDirectory() as tmp:
            with patch("hedge_desk.nightly.datetime", _FixedClock):
                with patch(
                    "hedge_desk.nightly.build_market_context",
                    side_effect=_fake_market_context,
                ):
                    report = run_nightly(
                        ["AAPL"], artifacts_dir=tmp, transport=_fake_transport,
                        chain_transport=_fake_chain_transport,
                        csp_transport=_fake_csp_transport,
                        rates_transport=_fake_rates_transport,
                        vix_transport=_fake_vix_transport,
                        macro_transport=_fake_rates_transport,
                oil_transport=_offline_transport,
                    )
            freshness = report["data_freshness"]
            self.assertEqual(freshness["expected_trading_day"], "2026-09-18")
            self.assertTrue(freshness["is_current"], freshness)
            self.assertEqual(freshness["as_of"], "2026-09-18")
            self.assertEqual(
                freshness["note"],
                "Running on 2026-09-18 close (current trading day).",
            )
            self.assertEqual(report["series"]["as_of"], "2026-09-18")
            self.assertTrue(
                report["report_path"].endswith("am-report-2026-09-18.json"),
                report["report_path"],
            )


if __name__ == "__main__":
    unittest.main()
