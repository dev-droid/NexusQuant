# Compliance & Best Practices Report

This document outlines how the `python-quant-platform` adheres to critical financial software development standards and where user attention is required.

## 1. Data Legitimacy & Sources
-   **Current Implementation**: Uses `yfinance` to fetch data from Yahoo Finance.
-   **Caveat**: `yfinance` is intended for personal/educational use only. It is **not** a licensed commercial data feed.
-   **Action Required**: For a production trading system, replace the `YahooDataLoader` with a connector to a licensed provider (e.g., Bloomberg, Refinitiv, IEX Cloud, or Polygon.io).
-   **Compliance Check**: Users must verify they have the right to use the data for their intended purpose (backtesting vs. redistribution).

## 2. Slippage & Commission Models
-   **Implementation**: 
    -   Slippage is modeled using percentage-based deviations in `cerebro.broker.set_slippage_perc`.
    -   Commissions are configurable via `cerebro.broker.setcommission`.
-   **Best Practice**: The default values in examples (0.1% slippage, 0.05% comms) are placeholders. Users should calibrate these to their specific broker's fee schedule and liquidity conditions.

## 3. Time Alignment & Timezones
-   **Implementation**: Data is ingested as time-series. Backtrader assumes aligned timestamps.
-   **Warning**: Crypto markets operate 24/7 (UTC), while Equities operate EST.
-   **Best Practice**: Always convert all data to **UTC** immediately upon ingestion (`DataProcessor.clean_ohlcv`) to avoid "Timezone Naive" errors or look-ahead bias caused by offset confusion.

## 4. Risk Control
-   **Implementation**: 
    -   `BaseStrategy` enforces `max_positions`.
    -   `RiskSizer` calculates position size based on `% Equity` at risk.
-   **Constraint**: Hard limits should be enforced at the `ExecutionHandler` level before sending orders to a live broker to prevent strategy logic bugs from draining accounts.

## 5. Credential Security
-   **Policy**: **NEVER** commit API keys to version control.
-   **Implementation**: `config/settings.yaml` contains placeholders (`YOUR_KEY_ID`).
-   **Best Practice**: Use Environment Variables (`os.environ['ALPACA_KEY']`) in production deployment. The `deploy.sh` script should optionally load a `.env` file (not committed to git).

## 6. Performance Constraints
-   **Design**: The current engine is **Event-Driven** (Backtrader), which allows realistic granular simulation but is slower for huge datasets.
-   **Optimization**: For initial large-universe screening, use **Vectorized** backtesting (e.g., `vectorbt` or pandas-based operations) before running detailed event-driven simulations.
-   **Resource**: Ensure `.parquet` files are used for storage to minimize I/O latency.
