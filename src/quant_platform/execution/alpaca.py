from .handler import ExecutionHandler
from ..backtest.events import OrderEvent

class AlpacaHandler(ExecutionHandler):
    """Execution handler for Alpaca (Paper/Live)."""

    def __init__(self, api_key: str, secret_key: str, base_url: str):
        self.api_key = api_key
        self.secret_key = secret_key
        self.base_url = base_url
        print("Initialized Alpaca Handler")

    def execute_order(self, event: OrderEvent):
        # Placeholder for actual API call
        print(f"Alpaca: Executing order {event}")
