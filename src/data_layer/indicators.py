"""
Technical indicators calculation.
"""
import pandas as pd
from typing import Dict, Optional, Tuple


def calculate_sma(prices: Dict[str, float], period: int) -> Optional[float]:
    """
    Calculate Simple Moving Average.
    
    Args:
        prices: Dictionary of date -> price
        period: SMA period
        
    Returns:
        Latest SMA value or None
    """
    if len(prices) < period:
        return None
    
    df = pd.DataFrame(list(prices.items()), columns=['Date', 'Price'])
    df['SMA'] = df['Price'].rolling(window=period).mean()
    
    return float(df['SMA'].iloc[-1]) if not pd.isna(df['SMA'].iloc[-1]) else None


def calculate_rsi(prices: Dict[str, float], period: int = 14) -> Optional[float]:
    """
    Calculate Relative Strength Index.
    
    Args:
        prices: Dictionary of date -> price
        period: RSI period (default 14)
        
    Returns:
        Latest RSI value or None
    """
    if len(prices) < period + 1:
        return None
    
    df = pd.DataFrame(list(prices.items()), columns=['Date', 'Price'])
    delta = df['Price'].diff()
    
    gain = (delta.where(delta > 0, 0)).rolling(window=period).mean()
    loss = (-delta.where(delta < 0, 0)).rolling(window=period).mean()
    
    rs = gain / loss
    rsi = 100 - (100 / (1 + rs))
    
    return float(rsi.iloc[-1]) if not pd.isna(rsi.iloc[-1]) else None


def calculate_returns(prices: Dict[str, float]) -> Tuple[float, float]:
    """
    Calculate total and daily average returns.
    
    Args:
        prices: Dictionary of date -> price
        
    Returns:
        Tuple of (total_return, avg_daily_return)
    """
    price_list = list(prices.values())
    
    if len(price_list) < 2:
        return 0.0, 0.0
    
    total_return = (price_list[-1] - price_list[0]) / price_list[0]
    
    df = pd.DataFrame(price_list, columns=['Price'])
    daily_returns = df['Price'].pct_change().dropna()
    avg_daily_return = float(daily_returns.mean())
    
    return total_return, avg_daily_return