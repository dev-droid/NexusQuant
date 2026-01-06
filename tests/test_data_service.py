import unittest
import pandas as pd
import shutil
from pathlib import Path
from quant_platform.data_service.service import DataService

class TestDataService(unittest.TestCase):
    def setUp(self):
        self.test_dir = "tests/data_cache"
        self.service = DataService(data_path=self.test_dir)
        
    def tearDown(self):
        # Clean up test data
        if Path(self.test_dir).exists():
            shutil.rmtree(self.test_dir)

    def test_fetch_and_cache(self):
        symbol = "AAPL"
        start = "2023-01-01"
        end = "2023-01-10"
        
        # Mock the fetcher to avoid real network call and column issues
        dummy_df = pd.DataFrame({
            'Open': [150.0], 'High': [155.0], 'Low': [149.0], 'Close': [152.0], 'Volume': [1000]
        }, index=pd.to_datetime(['2023-01-03']))
        
        # Inject mock
        original_fetch = self.service.fetcher.fetch_history
        self.service.fetcher.fetch_history = lambda s, st, en: dummy_df
        
        try:
            # 1. Fetch (Miss) -> Calls mock
            df = self.service.get_data(symbol, start, end, use_cache=True)
            self.assertFalse(df.empty)
            self.assertIn('Close', df.columns)
            
            # 2. Check Cache Created
            cache_path = Path(self.test_dir) / f"{symbol}_{start}_{end}_1D.parquet"
            self.assertTrue(cache_path.exists())
            
            # 3. Fetch (Hit) -> Loads from cache (no mock call needed, but mock is still there)
            df_cached = self.service.get_data(symbol, start, end, use_cache=True)
            self.assertTrue(df.equals(df_cached))
        finally:
            # Restore
            self.service.fetcher.fetch_history = original_fetch

    def test_processor(self):
        # Create dummy dirty data
        df = pd.DataFrame({
            'Open': [100, 100, 101],
            'High': [110, 110, 112],
            'Low': [90, 90, 95],
            'Close': [105, 105, 108],
            'Volume': [1000, 1000, 2000]
        }, index=[
            pd.Timestamp('2023-01-01'),
            pd.Timestamp('2023-01-01'), # Duplicate
            pd.Timestamp('2023-01-02')
        ])
        
        cleaned = self.service.processor.clean_ohlcv(df)
        self.assertEqual(len(cleaned), 2) # Should remove 1 duplicate

if __name__ == '__main__':
    unittest.main()
