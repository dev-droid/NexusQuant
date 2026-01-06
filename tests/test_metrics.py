import unittest
import pandas as pd
from quant_platform.utils.metrics import calculate_sharpe_ratio, calculate_max_drawdown

class TestMetrics(unittest.TestCase):
    def test_sharpe_ratio(self):
        # Flat returns -> 0 vol -> handling div by zero?
        # Our implementation returns 0 if std is 0
        returns_flat = pd.Series([0.01, 0.01, 0.01])
        self.assertEqual(calculate_sharpe_ratio(returns_flat), 0.0)

        # Consistent positive returns
        returns_pos = pd.Series([0.01, 0.02, 0.01, 0.02])
        sharpe = calculate_sharpe_ratio(returns_pos)
        self.assertGreater(sharpe, 0)

    def test_max_drawdown(self):
        # Peak at 100, drops to 50, recovers to 75
        prices = pd.Series([100, 80, 50, 60, 75])
        dd = calculate_max_drawdown(prices)
        # Drop from 100 to 50 is 50%
        self.assertEqual(dd, -0.50)
        
        # No drawdown
        prices_up = pd.Series([10, 11, 12, 13])
        self.assertEqual(calculate_max_drawdown(prices_up), 0.0)

if __name__ == '__main__':
    unittest.main()
