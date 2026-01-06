import backtrader as bt

class BaseStrategy(bt.Strategy):
    """
    Base Strategy class enforcing logging and common interfaces.
    """
    params = (
        ('debug', False),
        ('max_positions', 5), # Risk limit: max concurrent positions
    )

    def log(self, txt, dt=None):
        """Logging function for this strategy."""
        if self.params.debug:
            dt = dt or self.datas[0].datetime.date(0)
            print(f'{dt.isoformat()}, {txt}')

    def notify_order(self, order):
        """Handle order status updates."""
        if order.status in [order.Submitted, order.Accepted]:
            # Buy/Sell order submitted/accepted to/by broker - Nothing to do
            return

        # Check if an order has been completed
        if order.status in [order.Completed]:
            if order.isbuy():
                self.log(
                    f'BUY EXECUTED, Price: {order.executed.price:.2f}, '
                    f'Cost: {order.executed.value:.2f}, '
                    f'Comm: {order.executed.comm:.2f}'
                )
            elif order.issell():
                self.log(
                    f'SELL EXECUTED, Price: {order.executed.price:.2f}, '
                    f'Cost: {order.executed.value:.2f}, '
                    f'Comm: {order.executed.comm:.2f}'
                )

        elif order.status in [order.Canceled, order.Margin, order.Rejected]:
            self.log('Order Canceled/Margin/Rejected')

    def notify_trade(self, trade):
        """Handle trade status updates."""
        if not trade.isclosed:
            return

        self.log(f'OPERATION PROFIT, GROSS {trade.pnl:.2f}, NET {trade.pnlcomm:.2f}')

    def risk_check(self, data):
        """
        Perform pre-trade risk checks.
        Returns True if trade allowed, False otherwise.
        """
        # 1. Check max positions
        if len(self.broker.positions) >= self.params.max_positions:
            # Allow closing trades (if we have a position in this data)
            if self.getposition(data).size == 0:
                self.log(f'Risk Rejection: Max positions ({self.params.max_positions}) reached.')
                return False
        
        return True
