from quant_platform.data_service import DataService

def main():
    service = DataService(data_path="data/market_data")
    
    # 1. Get Daily Data (Fetches + Caches)
    print("Fetching AAPL Daily...")
    df_daily = service.get_data("AAPL", "2023-01-01", "2023-06-01")
    print(df_daily.head())
    
    # 2. Get Weekly Data (Resamples)
    # Note: Logic in service.py primarily handles fetching 1D and then we can resample.
    # We would ideally fetch high-res if we wanted accurate intra-day resampling.
    # For now, this demonstrates the flow.
    print("\nResampling to Weekly...")
    df_weekly = service.processor.resample_data(df_daily, '1W')
    print(df_weekly.head())

if __name__ == "__main__":
    main()
