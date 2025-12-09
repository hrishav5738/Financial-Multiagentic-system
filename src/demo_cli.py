"""
Simple CLI demo for testing the system.
"""
from src.core.schemas import UserRequest
from src.agents.orchestrator import run_orchestrator
from src.core.utils import format_currency, format_percentage


def main():
    """Run CLI demo."""
    print("=== Financial Agentic System Demo ===\n")
    
    ticker = input("Enter ticker symbol (e.g., AAPL): ").strip().upper()
    period = input("Enter period (3mo/6mo/1y) [default: 6mo]: ").strip() or "6mo"
    risk_pref = input("Risk preference (low/medium/high) [default: medium]: ").strip().lower() or "medium"
    
    print(f"\n🔄 Analyzing {ticker}...\n")
    
    request = UserRequest(ticker=ticker, period=period, risk_preference=risk_pref)
    response = run_orchestrator(request)
    
    if not response.success:
        print(f"❌ Error: {response.error_message}")
        return
    
    print(f"✅ Analysis Complete for {response.ticker}\n")
    print(f"{'='*60}")
    print(f"Latest Price: {format_currency(response.latest_price)}")
    print(f"{'='*60}\n")
    
    print("📊 TECHNICAL ANALYSIS")
    print(f"  Trend: {response.analysis.trend.upper()}")
    print(f"  RSI: {response.analysis.rsi:.1f}" if response.analysis.rsi else "  RSI: N/A")
    print(f"  Momentum: {response.analysis.momentum_description}")
    print(f"  Summary: {response.analysis.summary}\n")
    
    print("⚠️  RISK ASSESSMENT")
    print(f"  Risk Level: {response.risk.risk_level}")
    print(f"  Volatility: {format_percentage(response.risk.volatility)}")
    print(f"  Max Drawdown: {format_percentage(response.risk.max_drawdown)}")
    print(f"  Explanation: {response.risk.explanation}\n")
    
    print("🎯 GROUNDEDNESS SCORE")
    print(f"  Overall: {response.grounding.groundedness_score}/100")
    print(f"  {response.grounding.explanation}\n")


if __name__ == "__main__":
    main()