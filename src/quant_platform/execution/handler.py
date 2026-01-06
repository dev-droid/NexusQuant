from abc import ABC, abstractmethod
from ..backtest.events import OrderEvent

class ExecutionHandler(ABC):
    """Abstract base class for execution handlers."""

    @abstractmethod
    def execute_order(self, event: OrderEvent):
        """
        Execute the order.
        
        Args:
            event: OrderEvent containing order details.
        """
        pass
