from ..backtest.events import SignalEvent, OrderEvent

class Portfolio:
    """Computes orders based on signals and current holdings."""
    
    def __init__(self, initial_capital=100000.0):
        self.initial_capital = initial_capital
        self.current_capital = initial_capital
        self.positions = {}

    def update_signal(self, event: SignalEvent):
        """
        React to a SignalEvent and generate an OrderEvent.
        """
        print(f"Portfolio received signal: {event}")
        # Logic to generate OrderEvent based on risk management rules
        # return OrderEvent(...)
