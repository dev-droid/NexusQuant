import pandas as pd
import yfinance as yf
from .loader import DataLoader

class YahooDataLoader(DataLoader):
    """Data loader using yfinance."""

    def load_data(self, symbol: str, start_date: str, end_date: str) -> pd.DataFrame:
        print(f"Downloading {symbol} from {start_date} to {end_date}...")
        df = yf.download(symbol, start=start_date, end=end_date, progress=False)
        if df.empty:
            print(f"No data found for {symbol}")
            return pd.DataFrame()
        return df
