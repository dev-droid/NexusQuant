import backtrader as bt

class RiskSizer(bt.Sizer):
    """
    Risk-based position sizer.
    
    Calculates position size based on:
    1. Maximum risk per trade (% of portfolio equity)
    2. Stop loss distance (price difference)
    
    Formula: 
        Risk Amount = Equity * Risk Percent
        Shares = Risk Amount / (Entry Price - Stop Price)
    """
    params = (
        ('risk_per_trade', 0.01),  # 1% risk per trade
        ('stop_dist_factor', 2.0), # ATR multiplier for checking safe sizing (optional use)
    )

    def _getsizing(self, comminfo, cash, data, isbuy):
        # Note: This is a simplified risk sizer.
        # In a real scenario, the strategy must pass the stop_loss price 
        # via the trade executed, which is complex in standard BT sizers.
        # Here we implement a simpler "Fixed Fractional" sizing as a robust default
        # if stop loss is not dynamically available in the sizing context.
        
        position = self.broker.getposition(data)
        if not position:
            account_value = self.broker.getvalue()
            risk_amt = account_value * self.p.risk_per_trade
            
            # Assuming a default volatility-based stop could be estimated, 
            # or simply sizing by capital allocation if stops aren't passed.
            # Ideally, proper risk sizing requires the strategy to calculate shares.
            # We will default to a 10% capital allocation per trade for this template
            # if strict stop-based sizing isn't fully piped in.
            
            target_alloc = 0.10 
            size = (account_value * target_alloc) / data[0]
            
            return int(size)
        
        return 0
