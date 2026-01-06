# User Guide

## Quick Start

### 1. Installation
Clone the repo and run the deployment script:
```bash
./deploy.sh
```
This starts JupyterLab at [http://localhost:8888](http://localhost:8888).

### 2. Running Backtests
You can run the example backtest strategy using Docker:
```bash
docker-compose run --rm backtest
```
Or locally:
```bash
python run_backtest_example.py
```

## Developing Strategies

### Creating a New Strategy
1. Create a new file in `src/quant_platform/backtesting/strategies/`.
2. Inherit from `BaseStrategy`:
   ```python
   from .base import BaseStrategy
   
   class MyStrategy(BaseStrategy):
       params = (('my_param', 10),)
       
       def next(self):
           if self.data.close[0] > self.params.my_param:
               self.buy()
   ```

### Using Data Service
Fetch and cache data easily:
```python
from quant_platform.data_service import DataService

service = DataService()
df = service.get_data("AAPL", "2023-01-01", "2023-12-31")
```

## Configuration
- Modify `config/settings.yaml` for global paths and API keys.
- Modify `config/instruments.yaml` to define your universe.
