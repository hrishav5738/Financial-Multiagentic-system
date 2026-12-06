"""
Market data fetching using yfinance.
"""
import os
import tempfile
import yfinance as yf
from typing import Optional, Dict, Any
from datetime import datetime

# Ensure yfinance cache writes to a writable directory in serverless environments (e.g. Vercel /tmp)
if os.environ.get("VERCEL") or os.environ.get("AWS_LAMBDA_FUNCTION_NAME"):
    try:
        cache_dir = os.path.join(tempfile.gettempdir(), "py-yfinance")
        os.makedirs(cache_dir, exist_ok=True)
        if hasattr(yf, "set_tz_cache_location"):
            yf.set_tz_cache_location(cache_dir)
    except Exception:
        pass


def fetch_ticker_data(ticker: str, period: str = "6mo", interval: str = "1d") -> Optional[Dict[str, Any]]:
    """
    Fetch historical price data for a ticker.
    
    Args:
        ticker: Stock ticker symbol
        period: Time period (1mo, 3mo, 6mo, 1y, etc.)
        interval: Data interval (1d, 1h, etc.)
        
    Returns:
        Dictionary with prices and metadata or None if failed
    """
    try:
        stock = yf.Ticker(ticker)
        hist = stock.history(period=period, interval=interval)
        
        if hist.empty:
            return None
        
        prices = {str(date.date()): float(close) for date, close in hist['Close'].items()}
        volume = {str(date.date()): float(vol) for date, vol in hist['Volume'].items()}
        
        return {
            "ticker": ticker,
            "prices": prices,
            "volume": volume,
            "latest_price": float(hist['Close'].iloc[-1]),
            "latest_date": str(hist.index[-1].date())
        }
    except Exception as e:
        print(f"Error fetching data for {ticker}: {e}")
        return None


def fetch_fundamentals(ticker: str) -> Optional[Dict[str, Any]]:
    """
    Fetch fundamental data for a ticker.
    
    Args:
        ticker: Stock ticker symbol
        
    Returns:
        Dictionary with fundamental metrics or None
    """
    try:
        stock = yf.Ticker(ticker)
        info = stock.info
        
        return {
            "market_cap": info.get("marketCap"),
            "pe_ratio": info.get("trailingPE"),
            "sector": info.get("sector"),
            "industry": info.get("industry"),
            "company_name": info.get("longName", ticker),
            "currency": info.get("currency"), 
        }
    except Exception as e:
        print(f"Error fetching fundamentals for {ticker}: {e}")
        return None