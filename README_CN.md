# NexusQuant (Python 量化平台)

一个模块化、生产就绪的量化金融平台，旨在从简单的研究演变为成熟的研究和执行引擎。基于 **Python 3.10+**、**Backtrader**、**Pandas** 和 **Docker** 构建。

---

## 🚀 项目概览

本平台为现代量化分析师提供了一套全面的工具：
- **数据摄取 (Data Ingestion)**: 用于获取和缓存历史数据的强大管道（Yahoo Finance 等）。
- **信号生成 (Signal Generation)**: 用于创建 Alpha 因子和指标的灵活接口。
- **回测 (Backtesting)**: 
    - **事件驱动 (Event-Driven)**: 精确模拟真实的交易条件（滑点、费用、流动性）。
    - **矢量化 (Vectorized)**: 快速假设验证（通过模式支持）。
- **实盘执行 (Live Execution)**: 模块化设计，可插入券商适配器（例如 Alpaca、盈透证券）。
- **DevOps 就绪**: 具有 CI/CD 管道的 Docker 化环境。

---

## 📦 安装

###这也前提条件
- Docker & Docker Compose (推荐)
- Python 3.10+ (用于本地开发)

### 快速开始 (Docker)
最简单的入门方法是使用提供的部署脚本：

```bash
./deploy.sh
```
这将：
1. 构建多阶段 Docker 镜像。
2. 在 `http://localhost:8888` 启动 **JupyterLab** 用于研究。
3. 挂载本地目录以进行持久化开发。

### 本地开发
如果您通过本地运行：

```bash
# 克隆仓库
git clone <repo-url>
cd python-quant-platform

# 安装依赖
pip install -e .[dev,research]

# 运行测试以验证设置
pytest tests/
```

## ⚖️ 合规与最佳实践
请查看 [COMPLIANCE.md](COMPLIANCE.md) 以获取有关以下方面的关键信息：
- 数据许可
- 风险管理
- 安全与 API 密钥

---

## 🏗 架构

该项目遵循简洁的 `src` 布局：

```text
python-quant-platform/
├── config/                 # YAML 配置 (工具, 设置)
├── deploy.sh               # 一键部署脚本
├── docker-compose.yml      # 服务编排
├── docs/                   # 详细文档
├── examples/               # 使用示例
├── src/
│   └── quant_platform/
│       ├── backtesting/    # Backtrader 引擎 (策略, 调整器)
│       ├── data_service/   # 数据获取与缓存 (YFinance, Parquet)
│       └── utils/          # 指标与助手
├── tests/                  # 单元与集成测试
└── requirements.txt        # 生产依赖
```

---

## 💻 使用示例

### 1. 数据服务 (Data Service)
仅需一个命令即可在本地获取并缓存数据。数据以 Parquet 格式存储，以实现高速访问。

```python
from quant_platform.data_service import DataService

service = DataService(data_path="data/storage")
df = service.get_data("AAPL", start="2023-01-01", end="2023-12-31")
print(df.head())
```

### 2. 运行回测
使用带有风险管理的强大 **Backtrader** 引擎：

```bash
# 运行示例运行器
python run_backtest_example.py
```

`run_backtest_example.py` 的代码片段：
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

## ➕ 添加新策略

1.  导航到 `src/quant_platform/backtesting/strategies/`。
2.  创建一个新文件（例如，`mean_reversion.py`）。
3.  继承 `BaseStrategy` 以获得自动日志记录和风险检查。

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

## ⚠️ 金融数据注意事项

-   **幸存者偏差**: Yahoo Finance 数据通常仅包括当前上市的公司。请注意，因为排除了失败的公司，在这个范围内进行的回测可能看起来比实际情况要好。
-   **前瞻偏差**: 确保您的因子（例如，收益报告）使用的是*发布日期*，而不是*周期结束日期*。
-   **复权收盘价**: 默认情况下，`DataService` 使用自动复权的收盘价来计算拆分和股息。这对于计算准确的技术指标至关重要。
-   **市场时间**: 当前简单的回测循环假设是 24/7 或每日步长。对于日内策略，请确保正确处理市场开盘/收盘时间和数据缺口。

---

## 🧪 测试与 CI

我们使用 **GitHub Actions** 进行 CI。每次推送都会触发：
1.  **代码检查 (Linting)**: `flake8` 和 `black` 检查。
2.  **测试 (Testing)**: 完整的 `pytest` 套件执行。
3.  **Docker 构建**: 验证镜像构建成功。

要在本地运行测试：
```bash
pytest tests/ -v
```
