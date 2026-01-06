import yfinance as yf
import pandas as pd
import logging
import time

logger = logging.getLogger(__name__)

class DataFetcher:
    """
    Retrieves data from Yahoo Finance with error handling.
    """
    
    def fetch_history(self, symbol: str, start: str, end: str) -> pd.DataFrame:
        """
        Fetch historical data for a symbol.
        """
        logger.info(f"Fetching {symbol} from {start} to {end}")
        logger.warning("Using yfinance for data. Ensure compliance with Yahoo Finance terms of use. Not for commercial use.")
        try:
            # yfinance auto-adjusts by default if auto_adjust=True not specified, 
            # but often 'Adj Close' is preferred manually. 
            # We use auto_adjust=False to get raw 'Adj Close' column explicitly if needed,
            # or True to just get adjusted Open/High/Low/Close.
            # Let's use auto_adjust=True for simplicity in backtesting.
            df = yf.download(symbol, start=start, end=end, progress=False, auto_adjust=True)
            
            if df.empty:
                logger.warning(f"No data returned for {symbol}")
                return pd.DataFrame()

            # Handle MultiIndex columns (e.g. ('Close', 'AAPL'))
            if isinstance(df.columns, pd.MultiIndex):
                # If the second level is the ticker, we can drop it
                try:
                     df.columns = df.columns.get_level_values(0)
                except IndexError:
                     pass
            
            return df
        except Exception as e:
            logger.error(f"Error fetching {symbol}: {e}")
            raise
