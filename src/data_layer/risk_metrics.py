"""
Risk metrics calculation.
"""
import pandas as pd
import numpy as np
from typing import Dict


def calculate_volatility(prices: Dict[str, float], annualized: bool = True) -> float:
    """
    Calculate price volatility (standard deviation of returns).
    
    Args:
        prices: Dictionary of date -> price
        annualized: Whether to annualize the volatility
        
    Returns:
        Volatility value
    """
    df = pd.DataFrame(list(prices.values()), columns=['Price'])
    returns = df['Price'].pct_change().dropna()
    
    volatility = float(returns.std())
    
    if annualized:
        # Assuming daily data, annualize with sqrt(252)
        volatility *= np.sqrt(252)
    
    return volatility


def calculate_max_drawdown(prices: Dict[str, float]) -> float:
    """
    Calculate maximum drawdown.
    
    Args:
        prices: Dictionary of date -> price
        
    Returns:
        Maximum drawdown as a positive percentage
    """
    price_series = pd.Series(list(prices.values()))
    
    cumulative_max = price_series.cummax()
    drawdown = (price_series - cumulative_max) / cumulative_max
    
    max_dd = float(drawdown.min())
    
    return abs(max_dd)


def classify_risk_level(volatility: float, max_drawdown: float) -> str:
    """
    Classify risk level based on metrics.
    
    Args:
        volatility: Annualized volatility
        max_drawdown: Maximum drawdown
        
    Returns:
        Risk level: Low, Medium, or High
    """
    if volatility < 0.15 and max_drawdown < 0.10:
        return "Low"
    elif volatility > 0.30 or max_drawdown > 0.25:
        return "High"
    else:
        return "Medium"