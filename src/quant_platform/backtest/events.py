from dataclasses import dataclass
from datetime import datetime

class Event:
    """Base Event class."""
    pass

@dataclass
class MarketEvent(Event):
    """Event triggered when new market data is available."""
    timestamp: datetime
    symbol: str

@dataclass
class SignalEvent(Event):
    """Event triggered by Strategy to suggest a trade."""
    timestamp: datetime
    symbol: str
    signal_type: str # 'LONG', 'SHORT', 'EXIT'
    strength: float = 1.0

@dataclass
class OrderEvent(Event):
    """Event triggered to execute an order."""
    timestamp: datetime
    symbol: str
    order_type: str # 'MKT', 'LMT'
    quantity: int
    direction: str # 'BUY', 'SELL'

@dataclass
class FillEvent(Event):
    """Event triggered when an order is filled."""
    timestamp: datetime
    symbol: str
    quantity: int
    price: float
    commission: float
