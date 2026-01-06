import numpy as np
import pandas as pd

def calculate_sharpe_ratio(returns: pd.Series, risk_free_rate: float = 0.0, periods: int = 252) -> float:
    """
    Calculate the Sharpe Ratio.
    
    Args:
        returns: Series of period returns.
        risk_free_rate: Annualized risk-free rate.
        periods: Number of periods per year (default 252 for daily).
        
    Returns:
        float: Annualized Sharpe Ratio.
    """
    if returns.empty or returns.std() == 0:
        return 0.0
        
    # Adjust risk-free rate for the period
    rf_per_period = risk_free_rate / periods
    excess_returns = returns - rf_per_period
    
    return np.sqrt(periods) * (excess_returns.mean() / excess_returns.std())

def calculate_max_drawdown(prices: pd.Series) -> float:
    """
    Calculate Maximum Drawdown.
    
    Args:
        prices: Series of asset prices or portfolio values.
        
    Returns:
        float: Maximum drawdown as a negative percentage (e.g., -0.20 for 20% loss).
    """
    if prices.empty:
        return 0.0
        
    peak = prices.cummax()
    drawdown = (prices - peak) / peak
    return drawdown.min()

def calculate_cagr(start_value: float, end_value: float, years: float) -> float:
    """
    Calculate Compound Annual Growth Rate.
    """
    if start_value == 0 or years <= 0:
        return 0.0
    return (end_value / start_value) ** (1 / years) - 1
