import logging
import pandas as pd
from datetime import datetime
from .fetcher import DataFetcher
from .storage import DataStorage
from .processor import DataProcessor

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger("DataService")

class DataService:
    """
    Main entry point for Data Services.
    Integrates Fetching, Storage, and Processing.
    """
    def __init__(self, data_path: str = "data/storage"):
        self.fetcher = DataFetcher()
        self.storage = DataStorage(data_dir=data_path)
        self.processor = DataProcessor()

    def get_data(self, symbol: str, start: str, end: str, timeframe: str = '1D', use_cache: bool = True) -> pd.DataFrame:
        """
        Get data for a symbol, using cache if available.
        
        Args:
            symbol (str): Ticker symbol.
            start (str): Start date YYYY-MM-DD.
            end (str): End date YYYY-MM-DD.
            timeframe (str): Resampling rule (default '1D').
            use_cache (bool): Try loading from disk first.
            
        Returns:
            pd.DataFrame: Processed OHLCV data.
        """
        cache_key = f"{symbol}_{start}_{end}_{timeframe}"
        
        # 1. Try Cache
        if use_cache:
            data = self.storage.load_parquet(cache_key)
            if data is not None:
                logger.info(f"Cache hit for {cache_key}")
                return data

        # 2. Fetch from Source
        logger.info(f"Cache miss or force refresh for {symbol}")
        raw_data = self.fetcher.fetch_history(symbol, start, end)
        
        if raw_data.empty:
            logger.warning(f"No data found for {symbol}")
            return pd.DataFrame()

        # 3. Process (Clean)
        clean_data = self.processor.clean_ohlcv(raw_data)
        
        # 4. Resample if needed
        # Note: Yahoo returns daily data by default for long ranges.
        # If we asked for '1D', we might not need to resample, but it standardizes the format.
        if timeframe != '1D': # Assuming source is roughly 1D or higher res is not available easily via simple download
             # Logic gap: fetching intraday via yfinance requires specific interval params.
             # For this example, we assume we are just resampling potentially higher-res data 
             # down, or just standardizing daily data.
             pass
             
        final_data = self.processor.resample_data(clean_data, timeframe) if timeframe != '1D' else clean_data

        # 5. Save to Cache
        if use_cache and not final_data.empty:
            self.storage.save_parquet(final_data, cache_key)
            
        return final_data
