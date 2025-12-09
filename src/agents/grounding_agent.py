"""
Grounding Agent: Validates response groundedness.
"""
from datetime import datetime, timedelta
from ..core.schemas import GroundingResult, MarketData, AnalysisResult, RiskResult
from ..config import GROUNDING_WEIGHTS


def run_grounding_agent(
    market_data: MarketData,
    analysis: AnalysisResult,
    risk: RiskResult
) -> GroundingResult:
    """
    Assess groundedness of the generated response.
    
    Args:
        market_data: Original market data
        analysis: Analysis result
        risk: Risk assessment result
        
    Returns:
        GroundingResult with scores and explanation
    """
    # Data match score: Check if indicators align with actual data
    data_match = _calculate_data_match_score(market_data, analysis)
    
    # Consistency score: Check internal consistency
    consistency = _calculate_consistency_score(analysis, risk)
    
    # Freshness score: Check data recency
    freshness = _calculate_freshness_score(market_data)
    
    # Weighted final score
    weights = GROUNDING_WEIGHTS
    final_score = (
        data_match * weights["data_match"] +
        consistency * weights["consistency"] +
        freshness * weights["freshness"]
    ) * 100
    
    explanation = _generate_explanation(final_score, data_match, consistency, freshness)
    
    return GroundingResult(
        groundedness_score=round(final_score, 1),
        data_match_score=round(data_match * 100, 1),
        consistency_score=round(consistency * 100, 1),
        freshness_score=round(freshness * 100, 1),
        explanation=explanation
    )


def _calculate_data_match_score(market_data: MarketData, analysis: AnalysisResult) -> float:
    """Check if analysis matches actual data."""
    score = 1.0
    
    # Check if price is reasonable
    if analysis.sma_20 and abs(market_data.latest_price - analysis.sma_20) > analysis.sma_20:
        score -= 0.2
    
    # Check RSI bounds
    if analysis.rsi and (analysis.rsi < 0 or analysis.rsi > 100):
        score -= 0.3
    
    return max(0.0, score)


def _calculate_consistency_score(analysis: AnalysisResult, risk: RiskResult) -> float:
    """Check internal consistency between analysis and risk."""
    score = 1.0
    
    # High volatility should not pair with bullish trend in most cases
    if analysis.trend == "bullish" and risk.risk_level == "High":
        score -= 0.1
    
    return max(0.0, score)


def _calculate_freshness_score(market_data: MarketData) -> float:
    """Check data freshness."""
    # Assume data is fresh if it's recent
    # In real implementation, check actual date from market_data
    return 0.95  # Placeholder


def _generate_explanation(score: float, data_match: float, consistency: float, freshness: float) -> str:
    """Generate human-readable explanation."""
    if score >= 80:
        return f"High confidence: Data is fresh and analysis is well-grounded (Data: {data_match*100:.0f}%, Consistency: {consistency*100:.0f}%, Freshness: {freshness*100:.0f}%)"
    elif score >= 60:
        return f"Moderate confidence: Some minor discrepancies detected (Data: {data_match*100:.0f}%, Consistency: {consistency*100:.0f}%, Freshness: {freshness*100:.0f}%)"
    else:
        return f"Low confidence: Significant issues with data quality or consistency (Data: {data_match*100:.0f}%, Consistency: {consistency*100:.0f}%, Freshness: {freshness*100:.0f}%)"