from abc import ABC, abstractmethod
from ..backtest.events import  MarketEvent

class Strategy(ABC):
    """Abstract base class for strategies."""

    @abstractmethod
    def calculate_signal(self, event: MarketEvent):
        """
        Calculate signal based on market data.
        
        Args:
            event: MarketEvent triggering the strategy update.
        """
        pass
