import io
import json
import os
import tempfile
import unittest
import zipfile
from datetime import datetime, timezone
from pathlib import Path
from unittest.mock import patch

from hedge_desk.data import open_market_feeds as feeds
from hedge_desk.market_context import _cached_ticker_quotes


class FeedRecoveryTests(unittest.TestCase):
    def test_cftc_archive_preserves_latest_report_and_field_names(self):
        archive = io.BytesIO()
        with zipfile.ZipFile(archive, 'w') as zipped:
            zipped.writestr('FinFutYY.txt',
                'Market_and_Exchange_Names,Report_Date_as_YYYY-MM-DD,Open_Interest_All,Dealer_Positions_Long_All\n'
                'Old,2026-12-08,12,2\nNew,2026-12-15,34,7\n')
        with patch.object(feeds, '_fetch_json', side_effect=ValueError('503')), \
             patch.object(feeds, '_fetch_bytes', return_value=archive.getvalue()):
            result = feeds.cftc_cot()
        self.assertEqual(result.row_count, 1)
        self.assertEqual(result.rows[0]['market_and_exchange_names'], 'New')
        self.assertEqual(result.rows[0]['open_interest_all'], '34')
        self.assertEqual(result.rows[0]['report_date_as_yyyy_mm_dd'], '2026-12-15')
        self.assertIn('official-annual-archive', result.dataset)

    def test_injected_cftc_transport_never_falls_through_to_network(self):
        with self.assertRaises(ValueError):
            feeds.cftc_cot(transport=lambda url: (403, b'denied'))

    def test_cached_quotes_are_dated_scoped_and_expire(self):
        now = datetime(2026, 12, 19, 20, tzinfo=timezone.utc)
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / 'web').mkdir()
            path = root / 'web' / 'market-ticker.json'
            payload = {'generated_at': '2026-12-18T21:00:00Z', 'quotes': [
                {'symbol': 'SPY', 'price': 10, 'quote_time': '2026-12-18T20:00:00Z', 'source': 'test'},
                {'symbol': 'OTHER', 'price': 20, 'quote_time': '2026-12-18T20:00:00Z'},
                {'symbol': 'OLD', 'price': 5, 'quote_time': '2026-12-10T20:00:00Z'}]}
            path.write_text(json.dumps(payload))
            old = Path.cwd()
            try:
                os.chdir(root)
                result = _cached_ticker_quotes(('SPY', 'OLD'), now)
                self.assertEqual(result['status'], 'CACHED')
                self.assertEqual([r['symbol'] for r in result['observations']], ['SPY'])
                with self.assertRaises(ValueError):
                    _cached_ticker_quotes(('SPY',), datetime(2026, 12, 25, tzinfo=timezone.utc))
            finally:
                os.chdir(old)
