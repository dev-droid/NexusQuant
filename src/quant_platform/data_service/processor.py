import pandas as pd
import logging

logger = logging.getLogger(__name__)

class DataProcessor:
    """
    Cleans and processes market data.
    """
    
    def clean_ohlcv(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Clean OHLCV data: handle missing values, duplicates.
        """
        if df.empty:
            return df
            
        initial_rows = len(df)
        
        # Remove duplicates
        df = df[~df.index.duplicated(keep='first')]
        
        # Forward fill small gaps (e.g. holidays if listed), but strictly 
        # for market data locally we often prefer dropna or 0 volume check.
        # Here we drop rows with NaNs in critical columns.
        df = df.dropna(subset=['Close', 'Volume'])
        
        logger.info(f"Cleaned data: {initial_rows} -> {len(df)} rows")
        return df

    def resample_data(self, df: pd.DataFrame, rule: str) -> pd.DataFrame:
        """
        Resample OHLCV data.
        rule: pandas freq string (e.g. '1H', '1D', '1W')
        """
        if df.empty:
            return df
            
        agg_dict = {
            'Open': 'first',
            'High': 'max',
            'Low': 'min',
            'Close': 'last',
            'Volume': 'sum'
        }
        
        # Handle columns that might not exist or extra columns like 'Close' vs 'Adj Close'
        # if using auto_adjust=True, we have Open/High/Low/Close/Volume.
        
        try:
            resampled = df.resample(rule).agg(agg_dict)
            return resampled.dropna()
        except Exception as e:
            logger.error(f"Resampling error: {e}")
            raise
