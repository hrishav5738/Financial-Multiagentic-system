"""
Analysis Agent: Performs technical analysis.
"""
from typing import Dict, Optional
from ..data_layer import indicators
from ..core.schemas import AnalysisResult, MarketData
from ..core.utils import LLMClient, classify_trend
from ..config import SMA_SHORT_PERIOD, SMA_LONG_PERIOD, RSI_PERIOD


def run_analysis_agent(market_data: MarketData, llm_client: LLMClient) -> AnalysisResult:
    """
    Perform technical analysis on market data.
    
    Args:
        market_data: Market data object
        llm_client: LLM client for generating narrative
        
    Returns:
        AnalysisResult with technical indicators and summary
    """
    prices: Dict[str, float] = market_data.prices
    
    # Calculate indicators
    sma_20: Optional[float] = indicators.calculate_sma(prices, SMA_SHORT_PERIOD)
    sma_50: Optional[float] = indicators.calculate_sma(prices, SMA_LONG_PERIOD)
    rsi: Optional[float] = indicators.calculate_rsi(prices, RSI_PERIOD)
    total_return, _ = indicators.calculate_returns(prices)  # kept for future use if needed
    
    # Determine trend
    trend = classify_trend(market_data.latest_price, sma_20, sma_50)
    
    # Generate momentum description
    momentum = _describe_momentum(rsi)
    
    # Safe formatting for prompt
    latest_price_str = f"${market_data.latest_price:.2f}"
    sma_20_str = f"${sma_20:.2f}" if sma_20 is not None else "N/A"
    sma_50_str = f"${sma_50:.2f}" if sma_50 is not None else "N/A"
    rsi_str = f"{rsi:.1f}" if rsi is not None else "N/A"
    
    # Generate LLM-based summary
    prompt = f"""Analyze {market_data.ticker}:
- Current Price: {latest_price_str}
- 20-day SMA: {sma_20_str}
- 50-day SMA: {sma_50_str}
- RSI: {rsi_str}
- Trend: {trend}

Provide a brief technical analysis summary (2-3 sentences)."""
    
    summary = llm_client.generate_text(prompt)
    
    return AnalysisResult(
        trend=trend,
        sma_20=sma_20,
        sma_50=sma_50,
        rsi=rsi,
        summary=summary,
        momentum_description=momentum
    )


def _describe_momentum(rsi: Optional[float]) -> str:
    """Generate momentum description from RSI."""
    if rsi is None:
        return "Insufficient data for momentum analysis"
    
    if rsi > 70:
        return "Overbought - potential reversal risk"
    elif rsi < 30:
        return "Oversold - potential buying opportunity"
    else:
        return "Neutral momentum"
