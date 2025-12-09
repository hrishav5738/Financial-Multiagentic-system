"""
Orchestrator Agent: Coordinates all agents.
"""
from typing import Optional
from ..core.schemas import UserRequest, FinalResponse
from ..core.utils import LLMClient
from .data_agent import run_data_agent
from .analysis_agent import run_analysis_agent
from .risk_agent import run_risk_agent
from .grounding_agent import run_grounding_agent


def run_orchestrator(request: UserRequest, llm_client: Optional[LLMClient] = None) -> FinalResponse:
    """
    Orchestrate the multi-agent pipeline.
    
    Args:
        request: User request with ticker and preferences
        llm_client: LLM client (creates default if None)
        
    Returns:
        FinalResponse with complete analysis
    """
    if llm_client is None:
        llm_client = LLMClient()
    
    try:
        # Step 1: Data Agent
        market_data = run_data_agent(request.ticker, request.period)
        
        # Explicit None check is clearer
        if market_data is None:
            return FinalResponse(
                ticker=request.ticker,
                latest_price=None,
                analysis=None,
                risk=None,
                grounding=None,
                success=False,
                error_message=f"Failed to fetch data for {request.ticker}"
            )
        
        # Step 2: Analysis Agent
        analysis = run_analysis_agent(market_data, llm_client)
        
        # Step 3: Risk Agent
        risk = run_risk_agent(market_data, llm_client)
        
        # Step 4: Grounding Agent
        grounding = run_grounding_agent(market_data, analysis, risk)
        
        # Combine results
        return FinalResponse(
            ticker=market_data.ticker,
            latest_price=market_data.latest_price,
            currency=market_data.currency,
            analysis=analysis,
            risk=risk,
            grounding=grounding,
            success=True,
            error_message=None,
        )
        
    except Exception as e:
        return FinalResponse(
            ticker=request.ticker,
            latest_price=None,
            analysis=None,
            risk=None,
            grounding=None,
            success=False,
            error_message=f"Error during analysis: {str(e)}"
        )
