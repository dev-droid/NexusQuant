import pandas as pd
import os
from pathlib import Path
import logging

logger = logging.getLogger(__name__)

class DataStorage:
    """
    Handles local storage of market data using Parquet.
    """
    def __init__(self, data_dir: str = "data/storage"):
        self.data_dir = Path(data_dir)
        self.data_dir.mkdir(parents=True, exist_ok=True)

    def save_parquet(self, df: pd.DataFrame, filename: str):
        """Save DataFrame to Parquet."""
        try:
            path = self.data_dir / f"{filename}.parquet"
            df.to_parquet(path)
            logger.info(f"Saved data to {path}")
        except Exception as e:
            logger.error(f"Failed to save {filename}: {e}")
            raise

    def load_parquet(self, filename: str) -> pd.DataFrame:
        """Load DataFrame from Parquet."""
        path = self.data_dir / f"{filename}.parquet"
        if not path.exists():
            return None
        
        try:
            df = pd.read_parquet(path)
            logger.info(f"Loaded data from {path}")
            return df
        except Exception as e:
            logger.error(f"Failed to load {filename}: {e}")
            raise
