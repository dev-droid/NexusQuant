from abc import ABC, abstractmethod
import pandas as pd

class DataLoader(ABC):
    """Abstract base class for data loaders."""

    @abstractmethod
    def load_data(self, symbol: str, start_date: str, end_date: str) -> pd.DataFrame:
        """
        Load historical data for a symbol.
        
        Args:
            symbol: Ticker symbol.
            start_date: Start date (YYYY-MM-DD).
            end_date: End date (YYYY-MM-DD).
            
        Returns:
            pd.DataFrame: OHLCV data.
        """
        pass
