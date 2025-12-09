"""
Pydantic models and data structures for the system.
"""
from datetime import datetime
from typing import Optional, Dict, Any
from pydantic import BaseModel, Field


class UserRequest(BaseModel):
    """User input request."""
    ticker: str
    period: str = "6mo"
    risk_preference: str = "medium"  # low, medium, high


class MarketData(BaseModel):
    """Raw market data from data source."""
    ticker: str
    prices: Dict[str, float]  # date -> price
    latest_price: float
    volume: Optional[Dict[str, float]] = None
    fundamentals: Optional[Dict[str, Any]] = None
    currency: Optional[str] = None 


class AnalysisResult(BaseModel):
    """Technical analysis output."""
    trend: str  # bullish, bearish, sideways
    sma_20: Optional[float] = None
    sma_50: Optional[float] = None
    rsi: Optional[float] = None
    summary: str
    momentum_description: str


class RiskResult(BaseModel):
    """Risk assessment output."""
    risk_level: str  # Low, Medium, High
    volatility: float
    max_drawdown: float
    explanation: str


class GroundingResult(BaseModel):
    """Groundedness assessment."""
    groundedness_score: float = Field(..., ge=0, le=100)
    data_match_score: float
    consistency_score: float
    freshness_score: float
    explanation: str


class FinalResponse(BaseModel):
    """Complete orchestrated response."""
    ticker: str
    # 🔑 Make latest_price optional so you can omit/set None on error
    latest_price: Optional[float] = None
    currency: Optional[str] = None

    # 🔑 These are optional because on error you pass None
    analysis: Optional[AnalysisResult] = None
    risk: Optional[RiskResult] = None
    grounding: Optional[GroundingResult] = None

    timestamp: datetime = Field(default_factory=datetime.now)
    success: bool = True
    error_message: Optional[str] = None
