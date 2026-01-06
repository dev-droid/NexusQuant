import unittest
import pandas as pd
import numpy as np
from quant_platform.alpha.factors import calculate_moving_average, calculate_rsi

class TestFactors(unittest.TestCase):
    def setUp(self):
        # Create persistent dummy data
        self.prices = pd.Series([10, 11, 12, 13, 14, 15, 14, 13, 12, 11, 10], 
                                index=pd.date_range('2023-01-01', periods=11))

    def test_moving_average(self):
        window = 3
        ma = calculate_moving_average(self.prices, window)
        
        # Check first non-nan value
        # MA at index 2 (12): (10+11+12)/3 = 11
        self.assertAlmostEqual(ma.iloc[2], 11.0)
        self.assertTrue(np.isnan(ma.iloc[0]))

    def test_rsi(self):
        # Create a simple up then down pattern
        prices = pd.Series([10, 12, 14, 16, 18, 16, 14, 12, 10], 
                           index=pd.date_range('2023-01-01', periods=9))
        
        # RSI with small window to get values quickly
        rsi = calculate_rsi(prices, window=2)
        
        # The logic: 10->12 (gain 2), 12->14 (gain 2). Avg Gain=2. RS=inf -> RSI=100
        # Note: Depending on rolling mean init, might need more data points
        self.assertFalse(rsi.dropna().empty)
        
        # Check constraints
        self.assertTrue(rsi.max() <= 100)
        self.assertTrue(rsi.min() >= 0)

if __name__ == '__main__':
    unittest.main()
