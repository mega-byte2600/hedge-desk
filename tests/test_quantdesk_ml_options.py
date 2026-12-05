import unittest

from hedge_desk.quantdesk.ml_options import (
    OptionQuote,
    black_scholes_price,
    curate_option_quote,
    realized_volatility_20d,
)


class QuantDeskMLOptionsTests(unittest.TestCase):
    def test_black_scholes_call_price_is_reasonable(self):
        price = black_scholes_price("call", 100.0, 100.0, 30 / 365, 0.04, 0.0, 0.20)
        self.assertGreater(price, 1.0)
        self.assertLess(price, 5.0)

    def test_realized_volatility_uses_twenty_day_sequence(self):
        closes = [100.0, 101.0, 99.5, 100.5, 102.0, 103.0, 101.0, 100.0, 99.0, 98.5,
                  99.5, 100.5, 101.5, 102.5, 104.0, 103.5, 102.0, 101.0, 102.0, 103.0]
        vol = realized_volatility_20d(closes)
        self.assertGreater(vol, 0.0)
        self.assertLess(vol, 1.0)

    def test_realized_volatility_matches_pinned_rv20_convention(self):
        # Reference case: real SPY closes, Nov 5-Dec 3 2026 (Yahoo Finance,
        # unadjusted; printed in the 2026-12-04 nightly brief §5). Pinned
        # desk RV20 = 20 closes, 19 log returns, sample stdev x sqrt(252).
        # The iv-inputs file records realized_20d = 0.278371 for this window;
        # the population-stdev variant gives 0.2709 and must fail this band.
        closes = [733.00, 735.29, 752.69, 749.92, 759.81, 757.12, 754.37,
                  739.95, 732.44, 730.20, 715.87, 689.81, 722.29, 718.78,
                  716.70, 728.32, 732.92, 739.05, 738.86, 739.18]
        vol = realized_volatility_20d(closes)
        self.assertAlmostEqual(vol, 0.2784, places=4)

    def test_curated_row_has_bid_ask_and_distilled_labels_but_no_trade_authority(self):
        quote = OptionQuote(
            symbol="spy",
            option_type="call",
            underlying_price=500.0,
            strike=505.0,
            dte=35,
            risk_free_rate=0.04,
            dividend_yield=0.012,
            bid=6.10,
            ask=6.35,
            volume=120,
            open_interest=850,
            underlying_closes_20d=[
                490.0, 492.0, 491.5, 493.0, 494.5, 496.0, 497.5, 498.0, 499.0, 500.0,
                501.0, 500.5, 502.0, 503.0, 501.5, 500.0, 499.5, 501.0, 502.5, 500.0,
            ],
        )
        row = curate_option_quote(quote)
        self.assertEqual(row.symbol, "SPY")
        self.assertTrue(row.liquidity_pass)
        self.assertIn("market_bid", row.labels)
        self.assertIn("market_ask", row.labels)
        self.assertIn("distilled_mean", row.labels)
        self.assertFalse(row.trade_authorized)


if __name__ == "__main__":
    unittest.main()
