"""
Risk Agent: Assesses investment risk.
"""
from ..data_layer import risk_metrics
from ..core.schemas import RiskResult, MarketData
from ..core.utils import LLMClient, format_percentage


def run_risk_agent(market_data: MarketData, llm_client: LLMClient) -> RiskResult:
    """
    Assess risk for the investment.
    
    Args:
        market_data: Market data object
        llm_client: LLM client for generating explanation
        
    Returns:
        RiskResult with risk metrics and classification
    """
    prices = market_data.prices
    
    # Calculate risk metrics
    volatility = risk_metrics.calculate_volatility(prices)
    max_dd = risk_metrics.calculate_max_drawdown(prices)
    
    # Classify risk level
    risk_level = risk_metrics.classify_risk_level(volatility, max_dd)
    
    # Generate explanation
    prompt = f"""Explain the risk profile for {market_data.ticker}:
- Risk Level: {risk_level}
- Volatility: {format_percentage(volatility)}
- Max Drawdown: {format_percentage(max_dd)}

Provide a concise risk explanation (2-3 sentences) for an investor."""
    
    explanation = llm_client.generate_text(prompt)
    
    return RiskResult(
        risk_level=risk_level,
        volatility=volatility,
        max_drawdown=max_dd,
        explanation=explanation
    )