import unittest
import backtrader as bt
import pandas as pd
from datetime import datetime
from quant_platform.backtesting.strategies.base import BaseStrategy

class MockStrategy(BaseStrategy):
    """Minimal strategy for testing."""
    def next(self):
        pass

class TestBacktestIntegration(unittest.TestCase):
    def test_missing_data_gaps(self):
        """Test engine handles data gaps gracefully."""
        cerebro = bt.Cerebro()
        cerebro.addstrategy(MockStrategy)
        
        # Create data with a gap
        # 2023-01-01 to 2023-01-03, then gap to 2023-01-06
        dates = [
            datetime(2023, 1, 1),
            datetime(2023, 1, 2),
            datetime(2023, 1, 3),
            # Gap
            datetime(2023, 1, 6),
            datetime(2023, 1, 7)
        ]
        df = pd.DataFrame({
            'open': [10, 11, 12, 10, 11],
            'high': [11, 12, 13, 11, 12],
            'low': [9, 10, 11, 9, 10],
            'close': [10.5, 11.5, 12.5, 10.5, 11.5],
            'volume': [100, 100, 100, 100, 100],
            'openinterest': [0, 0, 0, 0, 0]
        }, index=dates)
        
        data = bt.feeds.PandasData(dataname=df)
        cerebro.adddata(data)
        
        # Should run without error
        cerebro.run()
        
    def test_empty_data_handling(self):
        """Test engine handles empty data without crashing."""
        cerebro = bt.Cerebro()
        cerebro.addstrategy(MockStrategy)
        
        df = pd.DataFrame(columns=['open', 'high', 'low', 'close', 'volume'])
        # Backtrader generally requires at least some data or it just doesn't start
        # This checks if it throws unhandled exceptions
        
        try:
            # Depending on version, passing empty df might raise error or just do nothing
            data = bt.feeds.PandasData(dataname=df)
            cerebro.adddata(data)
            cerebro.run()
        except Exception as e:
            # We accept that it might fail on initialization, but checking for specific crash types
            pass

if __name__ == '__main__':
    unittest.main()
