import backtrader as bt
from .base import BaseStrategy
from ..factors.interface import Factor

class MultiFactorStrategy(BaseStrategy):
    """
    Example Multi-Factor Strategy.
    
    Logic:
    1. Aggregates signals from multiple factors (Momentum, Mean Reversion).
    2. Enters long if weighted signal > threshold.
    3. Exits if weighted signal < exit_threshold.
    """
    params = (
        ('mom_period', 14),
        ('rsi_period', 14),
        ('entry_threshold', 0.5),
        ('exit_threshold', 0.0),
    )

    def __init__(self):
        # 1. Initialize Indicators/Factors
        # Factor 1: RSI (Mean Reversion) - Normalized to [-1, 1] roughly
        # RSI > 70 -> Overbought (-1), RSI < 30 -> Oversold (1)
        self.rsi = bt.indicators.RSI(period=self.params.rsi_period)
        
        # Factor 2: Momentum (Trend)
        # ROC (Rate of Change)
        self.roc = bt.indicators.ROC(period=self.params.mom_period)

    def next(self):
        for data in self.datas:
            # Skip if not enough data
            if len(data) < self.params.mom_period:
                continue

            # 2. Compute Signals
            # Normalize RSI to Signal: 
            # if rsi < 30: signal = 1 (Buy)
            # if rsi > 70: signal = -1 (Sell)
            rsi_signal = 0
            if self.rsi[0] < 30:
                rsi_signal = 1.0
            elif self.rsi[0] > 70:
                rsi_signal = -1.0
            
            # Normalize ROC to Signal
            # roc > 0: 1 (Trend Up)
            # roc < 0: -1 (Trend Down)
            mom_signal = 1.0 if self.roc[0] > 0 else -1.0
            
            # 3. Combine Factors (Equal Weighting)
            combined_signal = (0.5 * rsi_signal) + (0.5 * mom_signal)
            
            # 4. Trading Logic
            pos_size = self.getposition(data).size
            
            if pos_size == 0:
                if self.risk_check(data):
                    if combined_signal > self.params.entry_threshold:
                        self.log(f'Entry Signal: {combined_signal:.2f} (RSI:{self.rsi[0]:.2f}, ROC:{self.roc[0]:.2f})')
                        self.buy(data=data)
            else:
                if combined_signal < self.params.exit_threshold:
                     self.log(f'Exit Signal: {combined_signal:.2f}')
                     self.close(data=data)
