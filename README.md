# NexusQuant (Python Quant Platform)

A modular, production-ready quantitative finance platform designed to evolve from simple studies to a full-fledged research and executing engine. Built with **Python 3.10+**, **Backtrader**, **Pandas**, and **Docker**.

---

## 🚀 Project Overview

This platform provides a comprehensive suite of tools for the modern quantitative analyst:
- **Data Ingestion**: Robust pipelines for fetching and caching historical data (Yahoo Finance, etc.).
- **Signal Generation**: Flexible interfaces for creating alpha factors and indicators.
- **Backtesting**: 
    - **Event-Driven**: Accurate simulation of realistic trading conditions (slippage, fees, liquidity).
    - **Vectorized**: Rapid hypothesis testing (supported via patterns).
- **Live Execution**: Modular design to plug in broker adapters (e.g., Alpaca, Interactive Brokers).
- **DevOps Ready**: Dockerized environment with CI/CD pipelines.

---

## 📦 Installation

### Prerequisites
- Docker & Docker Compose (Recommended)
- Python 3.10+ (For local dev)

### Quick Start (Docker)
The easiest way to get started is using the provided deployment script:

```bash
./deploy.sh
```
This will:
1. Build the multi-stage Docker image.
2. Start **JupyterLab** for research at `http://localhost:8888`.
3. mount your local directory for persistent development.

### Local Development
If you prefer running locally:

```bash
# Clone repository
git clone <repo-url>
cd python-quant-platform

# Install dependencies
pip install -e .[dev,research]

# Run tests to verify setup
pytest tests/
```

## ⚖️ Compliance & Best Practices
Please review [COMPLIANCE.md](COMPLIANCE.md) for critical information regarding:
- Data Licensing
- Risk Management
- Security & API Keys

---

## 🏗 Architecture

The project follows a clean `src`-based layout:

```text
python-quant-platform/
├── config/                 # YAML Configuration (Instruments, Settings)
├── deploy.sh               # One-click deployment script
├── docker-compose.yml      # Service orchestration
├── docs/                   # Detailed documentation
├── examples/               # Usage examples
├── src/
│   └── quant_platform/
│       ├── backtesting/    # Backtrader Engine (Strategies, Sizers)
│       ├── data_service/   # Data Fetching & Caching (YFinance, Parquet)
│       └── utils/          # Metrics & Helpers
├── tests/                  # Unit & Integration Tests
└── requirements.txt        # Production dependencies
```

---

## 💻 Example Usage

### 1. Data Service
Fetch and cache data locally with a single command. Data is stored in Parquet format for high-speed access.

```python
from quant_platform.data_service import DataService

service = DataService(data_path="data/storage")
df = service.get_data("AAPL", start="2023-01-01", end="2023-12-31")
print(df.head())
```

### 2. Running a Backtest
Using the robust **Backtrader** engine with risk management:

```bash
# Run the example runner
python run_backtest_example.py
```

Code snippet from `run_backtest_example.py`:
```python
import backtrader as bt
from quant_platform.backtesting.strategies import MultiFactorStrategy
from quant_platform.backtesting.sizers import RiskSizer

cerebro = bt.Cerebro()
cerebro.addstrategy(MultiFactorStrategy, mom_period=14)
cerebro.addsizer(RiskSizer, risk_per_trade=0.02)
cerebro.run()
```

---

## ➕ Adding New Strategies

1.  Navigate to `src/quant_platform/backtesting/strategies/`.
2.  Create a new file (e.g., `mean_reversion.py`).
3.  Inherit from `BaseStrategy` to get automatic logging and risk checks.

```python
from .base import BaseStrategy
import backtrader as bt

class MeanReversion(BaseStrategy):
    def __init__(self):
        self.rsi = bt.indicators.RSI(self.data.close)
    
    def next(self):
        if self.rsi < 30:
            self.buy()
        elif self.rsi > 70:
            self.close()
```

---

## ⚠️ Financial Data Caveats

-   **Survivorship Bias**: Yahoo Finance data typically includes only currently listed companies. Be aware that backtests on this universe may look better than reality because failed companies are excluded.
-   **Look-Ahead Bias**: Ensure your factors (e.g., earnings reports) use the *publication date*, not the *period ending date*.
-   **Adjusted Close**: The `DataService` uses auto-adjusted close prices by default to account for splits and dividends. This is crucial for calculating accurate technical indicators.
-   **Market Hours**: The current simple backtest loop assumes 24/7 or daily steps. For intraday strategies, ensure you handle market open/close times and data gaps correctly.

---

## 🧪 Testing & CI

We use **GitHub Actions** for CI. Every push triggers:
1.  **Linting**: `flake8` and `black` checks.
2.  **Testing**: Full `pytest` suite execution.
3.  **Docker Build**: Verifies the image builds successfully.

To run tests locally:
```bash
pytest tests/ -v
```
