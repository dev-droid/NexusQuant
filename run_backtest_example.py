# Copyright (c) 2026 NexusQuant Contributors. All rights reserved.
# Licensed under the MIT License.

import datetime
import backtrader as bt
import pandas as pd
import numpy as np

# Mock generic CSV loader if external files needed, for now we generate dummy data
from quant_platform.backtesting.strategies.multifactor import MultiFactorStrategy
from quant_platform.backtesting.sizers.risk import RiskSizer

def run():
    cerebro = bt.Cerebro()

    # 1. Add Strategy
    cerebro.addstrategy(MultiFactorStrategy, debug=True)

    # 2. Add Data (Generating Dummy OHLCV)
    # in practice: data = bt.feeds.PandasData(dataname=df)
    dates = pd.date_range(start='2023-01-01', periods=100)
    data = bt.feeds.PandasData(
        dataname=pd.DataFrame({
            'open': np.random.uniform(100, 110, size=100),
            'high': np.random.uniform(110, 120, size=100),
            'low': np.random.uniform(90, 100, size=100),
            'close': np.random.uniform(95, 115, size=100),
            'volume': np.random.randint(1000, 10000, size=100),
            'openinterest': 0
        }, index=dates)
    )
    cerebro.adddata(data, name='DUMMY_ASSET')

    # 3. Configure Implementation Shortfalls
    cerebro.broker.setcash(100000.0)
    
    # Slippage: 0.1% slippage for market orders
    cerebro.broker.set_slippage_perc(perc=0.001) 
    
    # Commission: 0.05% per trade (Crypto style) or fixed per share (Stock style)
    # Here using percent based
    cerebro.broker.setcommission(commission=0.0005)

    # 4. Add Sizer (Risk Managed)
    cerebro.addsizer(RiskSizer, risk_per_trade=0.02)

    print('Starting Portfolio Value: %.2f' % cerebro.broker.getvalue())
    cerebro.run()
    print('Final Portfolio Value: %.2f' % cerebro.broker.getvalue())

if __name__ == '__main__':
    run()
