"""
Data Agent: Fetches market data.
"""
from typing import Optional
from ..data_layer import market_data
from ..core.schemas import MarketData


def run_data_agent(ticker: str, period: str = "6mo") -> Optional[MarketData]:
    """
    Fetch market data for the given ticker.
    
    Args:
        ticker: Stock ticker symbol
        period: Time period for historical data
        
    Returns:
        MarketData object or None if failed
    """
    # Fetch price data
    data = market_data.fetch_ticker_data(ticker, period)
    
    if not data:
        return None
    
    # Fetch fundamentals
    fundamentals = market_data.fetch_fundamentals(ticker)

    if fundamentals is not None:
        currency=fundamentals.get("currency")
    else:
        currency=None
    
    return MarketData(
        ticker=data["ticker"],
        prices=data["prices"],
        latest_price=data["latest_price"],
        volume=data.get("volume"),
        fundamentals=fundamentals,
        currency=currency,
    )