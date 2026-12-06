"""
agent.py — Master Knowledge Base & System Blueprint for Agents
============================================================

Purpose
-------
This file serves as the single-source-of-truth technical specification for any
AI coding agent, autonomous researcher, or developer onboarding onto the
**Multi Agent Stock Analysis System** (`financial-agentic-system`).

Reading or importing this module gives an agent complete, verified knowledge of:
1. Project identity, branding rules, and deprecated/removed features.
2. Complete workspace directory & file inventory.
3. Multi-agent pipeline architecture, execution order, and data contracts.
4. Data layer algorithms (yfinance ingestion, SMA, RSI, returns, volatility, max drawdown).
5. Grounding & zero-hallucination scoring weights and rules.
6. LLM synthesis layer and deterministic quantitative fallback engine.
7. FastAPI backend endpoints, request/response schemas, security middleware, and validation.
8. Frontend UI shell, interactive trajectory chart, 4-tab Investment Decision & Technical Summary,
   Compare Stocks matrix, and Analysis History audit log.
9. Configuration constants, environment variables, MCP tooling, and CLI/Streamlit entrypoints.
10. Runtime commands (Windows PowerShell + venv) and known limitations / technical debt.

Usage
-----
- Read directly as documentation, OR
- Import in Python:
      import agent
      knowledge = agent.get_project_knowledge()
      api_spec = agent.get_section("fastapi_application")
- Execute from CLI to dump a JSON or summary briefing:
      .\\venv\\Scripts\\python.exe agent.py
      .\\venv\\Scripts\\python.exe agent.py --json
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any, Dict, List


PROJECT_ROOT_PATH = Path(__file__).resolve().parent


PROJECT_KNOWLEDGE: Dict[str, Any] = {
    # =========================================================================
    # 1. PROJECT IDENTITY & BRANDING RULES
    # =========================================================================
    "identity": {
        "project_name": "Multi Agent Stock Analysis System",
        "workspace_folder": "financial-agentic-system",
        "fastapi_app_title": "Multi Agent Stock Analysis System",
        "fastapi_app_version": "2.5.0",
        "license": "MIT (see LICENSE)",
        "primary_entrypoint": "fastapi_app.py",
        "alternate_entrypoints": [
            "src/demo_cli.py (Interactive Terminal CLI)",
            "streamlit_app.py (Legacy/Alternate Streamlit UI)",
        ],
        "branding_constraints": [
            "ALWAYS brand the system as 'Multi Agent Stock Analysis System'.",
            "NEVER re-introduce legacy branding such as 'FinSight AI', 'FinSight AI Pro', or mock personas like 'Elena Rostova' / 'ER'.",
            "NEVER display raw placeholder strings such as '[LLM Response for: ...]'.",
        ],
        "removed_sections_do_not_readd": [
            "Overview (/overview now 301-redirects to /stock-analysis)",
            "Watchlist (/watchlist now 301-redirects to /stock-analysis)",
            "AI Research Assistant (/ai-research and /ai-research-assistant now 301-redirect to /stock-analysis)",
            "Autonomous Synthesis Memo (replaced by the 4-tab 'Investment Decision & Technical Summary' section)",
        ],
    },

    # =========================================================================
    # 2. DIRECTORY & FILE INVENTORY
    # =========================================================================
    "directory_structure": {
        "root_files": {
            "agent.py": "This file — exhaustive structured knowledge base for AI/human agents.",
            "fastapi_app.py": "Full-stack FastAPI server (~2,334 lines) serving REST APIs and Tailwind/SVG HTML views.",
            "streamlit_app.py": "Alternate Streamlit dashboard (256 lines) calling run_orchestrator() directly.",
            "requirements.txt": "Python package dependencies (fastapi, uvicorn, pydantic, python-dotenv, yfinance, pandas, numpy, streamlit, matplotlib, plotly).",
            "README.md": "Human-readable architecture, installation, security, and indicator guide.",
            "LICENSE": "MIT License.",
            ".env": "Local secret environment file (gitignored; NOT committed).",
            ".env.example": "Sanitized template listing GEMINI_API_KEY and STITCH_API_KEY.",
            ".gitignore": "Ignores venv/, .env*, *.pem, *.key, .agent/, .agents/, .mcp.json, __pycache__/, logs/.",
            ".mcp.json": "Root Stitch MCP server proxy configuration referencing STITCH_API_KEY.",
        },
        "folders": {
            ".agent/": "Workspace MCP config folder (.agent/mcp_config.json). Note: duplicate .agents/ folder was removed during cleanup.",
            "src/": "Core Python package containing configuration, multi-agent modules, schemas, utilities, and data layer.",
            "stitch_templates/": "2 preserved Google Stitch HTML design references (10 -> 2 cleaned): Stock Analysis & Compare Stocks.",
            "venv/": "Local Python 3.13 virtual environment (contains fastapi, uvicorn, yfinance, pandas, numpy, pydantic, plotly, streamlit).",
        },
        "src_modules": {
            "src/__init__.py": "Package marker.",
            "src/config.py": "Global paths, default ticker/period/interval, SMA/RSI periods, risk thresholds, grounding weights, LLM defaults.",
            "src/demo_cli.py": "Interactive CLI demo prompting for ticker, period, and risk preference.",
            "src/agents/__init__.py": "Package marker.",
            "src/agents/orchestrator.py": "Master coordinator running Data -> Analysis -> Risk -> Grounding pipeline.",
            "src/agents/data_agent.py": "Fetches OHLCV close/volume history and company fundamentals via yfinance.",
            "src/agents/analysis_agent.py": "Computes SMA-20, SMA-50, RSI-14, trend classification, momentum description, and narrative summary.",
            "src/agents/risk_agent.py": "Computes annualized volatility, max drawdown, risk classification, and risk explanation.",
            "src/agents/grounding_agent.py": "Computes data_match, consistency, freshness, and weighted groundedness score (0-100).",
            "src/core/__init__.py": "Package marker.",
            "src/core/schemas.py": "Pydantic BaseModels: UserRequest, MarketData, AnalysisResult, RiskResult, GroundingResult, FinalResponse.",
            "src/core/utils.py": "LLMClient (Gemini + quantitative deterministic fallback), format_currency, format_percentage, classify_trend.",
            "src/data_layer/__init__.py": "Package marker.",
            "src/data_layer/market_data.py": "yfinance wrappers: fetch_ticker_data() and fetch_fundamentals().",
            "src/data_layer/indicators.py": "Technical math: calculate_sma(), calculate_rsi(), calculate_returns().",
            "src/data_layer/risk_metrics.py": "Risk math: calculate_volatility(), calculate_max_drawdown(), classify_risk_level().",
        },
    },

    # =========================================================================
    # 3. CONFIGURATION CONSTANTS (src/config.py)
    # =========================================================================
    "configuration": {
        "PROJECT_ROOT": "Path(__file__).parent.parent",
        "DATA_DIR": "PROJECT_ROOT / 'data' (note: directory may not exist unless created)",
        "SAMPLES_DIR": "DATA_DIR / 'samples'",
        "DEFAULT_TICKER": "AAPL",
        "DEFAULT_PERIOD": "6mo",
        "DEFAULT_INTERVAL": "1d",
        "SMA_SHORT_PERIOD": 20,
        "SMA_LONG_PERIOD": 50,
        "RSI_PERIOD": 14,
        "VOLATILITY_LOW": 0.15,
        "VOLATILITY_HIGH": 0.30,
        "GROUNDING_WEIGHTS": {
            "data_match": 0.4,
            "consistency": 0.3,
            "freshness": 0.3,
        },
        "LLM_MODEL": "gemini-pro",
        "LLM_TEMPERATURE": 0.7,
    },

    # =========================================================================
    # 4. PYDANTIC DATA SCHEMAS (src/core/schemas.py)
    # =========================================================================
    "schemas": {
        "UserRequest": {
            "ticker": "str",
            "period": "str = '6mo'",
            "risk_preference": "str = 'medium'  # low, medium, high",
        },
        "MarketData": {
            "ticker": "str",
            "prices": "Dict[str, float]  # ISO date 'YYYY-MM-DD' -> closing price",
            "latest_price": "float",
            "volume": "Optional[Dict[str, float]] = None",
            "fundamentals": "Optional[Dict[str, Any]] = None",
            "currency": "Optional[str] = None",
        },
        "AnalysisResult": {
            "trend": "str  # 'bullish', 'bearish', or 'sideways'",
            "sma_20": "Optional[float] = None",
            "sma_50": "Optional[float] = None",
            "rsi": "Optional[float] = None",
            "summary": "str",
            "momentum_description": "str",
        },
        "RiskResult": {
            "risk_level": "str  # 'Low', 'Medium', or 'High'",
            "volatility": "float  # annualized decimal e.g. 0.142 = 14.2%",
            "max_drawdown": "float  # positive decimal e.g. 0.084 = 8.4%",
            "explanation": "str",
        },
        "GroundingResult": {
            "groundedness_score": "float (0..100)",
            "data_match_score": "float (0..100)",
            "consistency_score": "float (0..100)",
            "freshness_score": "float (0..100)",
            "explanation": "str",
        },
        "FinalResponse": {
            "ticker": "str",
            "latest_price": "Optional[float] = None",
            "currency": "Optional[str] = None",
            "analysis": "Optional[AnalysisResult] = None",
            "risk": "Optional[RiskResult] = None",
            "grounding": "Optional[GroundingResult] = None",
            "timestamp": "datetime (default_factory=datetime.now)",
            "success": "bool = True",
            "error_message": "Optional[str] = None",
        },
    },

    # =========================================================================
    # 5. MULTI-AGENT PIPELINE ARCHITECTURE
    # =========================================================================
    "agent_pipeline": {
        "orchestrator": {
            "function": "src.agents.orchestrator.run_orchestrator(request: UserRequest, llm_client: Optional[LLMClient] = None) -> FinalResponse",
            "execution_order": [
                "0. Instantiates LLMClient() if llm_client is None.",
                "1. Calls run_data_agent(request.ticker, request.period) -> MarketData | None.",
                "   If None, immediately returns FinalResponse(success=False, error_message='Failed to fetch data for <ticker>').",
                "2. Calls run_analysis_agent(market_data, llm_client) -> AnalysisResult.",
                "3. Calls run_risk_agent(market_data, llm_client) -> RiskResult.",
                "4. Calls run_grounding_agent(market_data, analysis, risk) -> GroundingResult.",
                "5. Combines into FinalResponse(success=True, ...). Catches any exception and returns FinalResponse(success=False).",
            ],
        },
        "data_agent": {
            "function": "src.agents.data_agent.run_data_agent(ticker: str, period: str = '6mo') -> Optional[MarketData]",
            "behavior": [
                "Calls market_data.fetch_ticker_data(ticker, period) -> yfinance Ticker.history(period=period, interval='1d').",
                "Extracts Close prices dict ({'YYYY-MM-DD': float}) and Volume dict.",
                "Calls market_data.fetch_fundamentals(ticker) -> yfinance Ticker.info: market_cap, pe_ratio (trailingPE), sector, industry, company_name (longName), currency.",
                "Returns MarketData or None if historical DataFrame is empty or fetch fails.",
            ],
        },
        "analysis_agent": {
            "function": "src.agents.analysis_agent.run_analysis_agent(market_data: MarketData, llm_client: LLMClient) -> AnalysisResult",
            "behavior": [
                "Calculates sma_20 (window=20), sma_50 (window=50), rsi (period=14), and returns.",
                "Calls classify_trend(latest_price, sma_20, sma_50):",
                "  - 'bullish' if latest_price > sma_20 > sma_50",
                "  - 'bearish' if latest_price < sma_20 < sma_50",
                "  - 'sideways' otherwise (or if either SMA is None).",
                "Generates momentum_description via _describe_momentum(rsi):",
                "  - rsi is None -> 'Insufficient data for momentum analysis'",
                "  - rsi > 70 -> 'Overbought - potential reversal risk'",
                "  - rsi < 30 -> 'Oversold - potential buying opportunity'",
                "  - else -> 'Neutral momentum'",
                "Generates narrative summary via llm_client.generate_text(prompt).",
            ],
        },
        "risk_agent": {
            "function": "src.agents.risk_agent.run_risk_agent(market_data: MarketData, llm_client: LLMClient) -> RiskResult",
            "behavior": [
                "Calculates annualized volatility: std(daily_pct_returns) * sqrt(252).",
                "Calculates max_drawdown: abs(min((price - cummax) / cummax)) as a positive decimal.",
                "Classifies risk_level via classify_risk_level(volatility, max_dd):",
                "  - 'Low' if volatility < 0.15 and max_drawdown < 0.10",
                "  - 'High' if volatility > 0.30 or max_drawdown > 0.25",
                "  - 'Medium' otherwise.",
                "Generates explanation via llm_client.generate_text(prompt).",
            ],
        },
        "grounding_agent": {
            "function": "src.agents.grounding_agent.run_grounding_agent(market_data, analysis, risk) -> GroundingResult",
            "scoring_formula": "(data_match * 0.4 + consistency * 0.3 + freshness * 0.3) * 100",
            "sub_scores": {
                "data_match": "Starts at 1.0; -0.2 if abs(latest_price - sma_20) > sma_20; -0.3 if rsi outside [0, 100]. Clamped >= 0.0.",
                "consistency": "Starts at 1.0; -0.1 if trend == 'bullish' and risk_level == 'High'. Clamped >= 0.0.",
                "freshness": "Currently returns fixed placeholder 0.95 (95.0%).",
            },
            "confidence_bands": ">=80 High confidence, >=60 Moderate confidence, <60 Low confidence.",
        },
    },

    # =========================================================================
    # 6. LLM CLIENT & DETERMINISTIC FALLBACK (src/core/utils.py)
    # =========================================================================
    "llm_layer": {
        "class": "src.core.utils.LLMClient(model='gemini-pro', temperature=0.7)",
        "api_integration": [
            "Reads GEMINI_API_KEY or GOOGLE_API_KEY from os.environ.",
            "If present and google.generativeai imports cleanly, initializes genai.GenerativeModel(model).",
            "If Gemini fails or no API key is configured, silently falls back to the deterministic Intelligent Financial Synthesis Engine.",
        ],
        "fallback_branches": [
            "Technical analysis prompt ('Analyze' and 'SMA' in prompt) -> parses ticker, Trend, RSI and returns tailored 3-sentence technical commentary.",
            "Risk profile prompt ('risk profile' in prompt.lower()) -> parses ticker and Risk Level (low/high/medium) and returns capital risk narrative.",
            "Default clean fallback -> 'Multi-agent consensus confirms verified market telemetry with quantitative indicator convergence.'",
        ],
        "formatting_helpers": {
            "format_currency": "Supports USD ($), INR (₹), EUR (€), GBP (£), JPY (¥), CNY (¥), CAD (C$), AUD (A$), CHF.",
            "format_percentage": "Converts decimal fraction to percentage string with 2 decimals, e.g. 0.1234 -> '12.34%'.",
        },
    },

    # =========================================================================
    # 7. FASTAPI BACKEND & API CONTRACT (fastapi_app.py)
    # =========================================================================
    "fastapi_application": {
        "startup_env_loading": "_load_env_file('.env') parses key=value pairs into os.environ without requiring external dotenv.",
        "state_storage": "_history = deque(maxlen=10) in-memory ring buffer storing the last 10 unique consecutive stock analyses.",
        "security_controls": {
            "http_security_headers_middleware": [
                "X-Content-Type-Options: nosniff",
                "X-Frame-Options: SAMEORIGIN",
                "X-XSS-Protection: 1; mode=block",
                "Referrer-Policy: strict-origin-when-cross-origin",
            ],
            "cors_middleware": "allow_origins=['*'], allow_credentials=False, allow_methods=['GET', 'POST', 'OPTIONS'], allow_headers=['*'].",
            "input_validation": {
                "VALID_TICKER_RE": r"^[A-Z0-9\.\^=_-]{1,20}$",
                "ALLOWED_PERIODS": ["1mo", "3mo", "6mo", "1y", "2y", "5y", "ytd", "max"],
                "ALLOWED_RISK": ["low", "medium", "high"],
            },
        },
        "routes": {
            "GET /": "Serves Stock Analysis primary dashboard view.",
            "GET /stock-analysis": "Serves Stock Analysis primary dashboard view.",
            "GET /compare-stocks": "Serves Compare Stocks dual-ticker view & matrix.",
            "GET /analysis-history": "Serves Analysis History table (last 10 analyses, auto-refreshes every 10s).",
            "GET /api/history": "Returns {'history': list(_history)}.",
            "POST /api/analyze": {
                "request_model": "AnalysisPayload(ticker: str, period: str = '6mo', risk_preference: str = 'medium')",
                "pipeline": [
                    "Validates ticker against VALID_TICKER_RE (returns HTTP 400 on invalid/empty ticker).",
                    "Normalizes invalid period -> '6mo' and invalid risk_preference -> 'medium'.",
                    "Runs run_orchestrator(request).",
                    "Note: calls run_data_agent(ticker, period) again to get full prices_dict, volume_dict, and fundamentals.",
                    "Computes prev_close, change, pct_change, 5-day day_high/day_low, recommendation, conviction, target_low/target_high.",
                    "Calls build_investment_summary(...) to construct structured 4-pillar verdict payload.",
                    "Prepends summary entry to _history deque if ticker differs from _history[0].",
                ],
                "response_keys": [
                    "success", "ticker", "company_name", "currency", "latest_price",
                    "prev_close", "change", "pct_change", "day_high", "day_low",
                    "sector", "pe_ratio", "market_cap", "prices", "volumes",
                    "analysis {trend, sma_20, sma_50, rsi, momentum, summary}",
                    "risk {risk_level, volatility, max_drawdown, explanation}",
                    "grounding {score, data_match, consistency, freshness, explanation}",
                    "thesis {recommendation, conviction, target_low, target_high}",
                    "investment_summary {verdict_text, decision_tag, badge_color, verdict_rationale, target_window, conviction, company, ticker, curr_price, sma, rsi, groundedness}",
                ],
            },
            "GET /overview": "301 RedirectResponse -> /stock-analysis",
            "GET /watchlist": "301 RedirectResponse -> /stock-analysis",
            "GET /ai-research-assistant": "301 RedirectResponse -> /stock-analysis",
            "GET /ai-research": "301 RedirectResponse -> /stock-analysis",
        },
        "investment_decision_logic": {
            "function": "fastapi_app.build_investment_summary(...)",
            "verdict_matrix": [
                "trend == 'bullish' and risk_level in ('Low', 'Medium') and rsi < 68 -> 'RECOMMENDED TO INVEST (BUY)' / 'YES — HIGH CONVICTION' (emerald)",
                "trend == 'bullish' and risk_level in ('Low', 'Medium') and rsi >= 68 -> 'ACCUMULATE ON PULLBACKS (WAIT FOR DIP)' / 'YES — ACCUMULATE ON DIPS' (cyan)",
                "trend == 'bearish' -> 'DO NOT INVEST / REDUCE EXPOSURE' / 'NO — AVOID ALLOCATION' (rose)",
                "else (sideways or bullish+High risk) -> 'HOLD & MONITOR (NEUTRAL RANGE)' / 'WAIT — NEUTRAL CONSOLIDATION' (amber)",
            ],
            "target_window_formula": "Bullish: [1.04 * latest_price, 1.12 * latest_price]; Non-bullish: [0.95 * latest_price, 0.98 * latest_price]",
            "conviction_scores": "88.5% (bullish Low/Med risk), 78.0% (bearish), 65.0% (sideways/other)",
        },
    },

    # =========================================================================
    # 8. FRONTEND UI SYSTEM & INTERACTIVE COMPONENTS
    # =========================================================================
    "frontend_ui": {
        "shell": "render_uniform_shell(active_tab, page_title, content_html) in fastapi_app.py",
        "styling_stack": [
            "Tailwind CSS CDN (darkMode: 'class')",
            "Google Fonts: Inter & JetBrains Mono",
            "Google Material Symbols Outlined icons",
            "Dark/Light mode persisted in localStorage.getItem('theme') (defaults to 'dark')",
        ],
        "navigation_sidebar": [
            "Stock Analysis (/stock-analysis)",
            "Compare Stocks (/compare-stocks)",
            "Analysis History (/analysis-history)",
        ],
        "topbar_quick_tickers": ["TCS.NS", "AAPL", "NVDA", "RELIANCE.NS", "MSFT"],
        "stock_analysis_view": {
            "default_ticker_on_load": "TCS.NS (or sessionStorage.getItem('quickTicker') from Compare/History replay)",
            "period_buttons": ["1mo", "3mo", "6mo (default)", "1y", "5y"],
            "kpi_cards": [
                "Execution Price & Range (with low-to-high range bar)",
                "Algorithmic Trend (BULLISH / BEARISH / SIDEWAYS + SMA-20 / SMA-50 subtitle)",
                "Quant Risk Profile (volatility %, risk badge, spectrum meter, Vol & Max DD)",
                "Model Groundedness (score %, accuracy progress bar)",
            ],
            "trajectory_chart": {
                "function": "renderSvgCurve(prices, currency) inside SVG #priceSvg (viewBox 840x330)",
                "features": [
                    "Y-axis dynamic price scale ticks and dashed gridlines",
                    "X-axis formatted timeline dates (Month 'YY + year boundaries)",
                    "Gradient-filled close price curve + rolling SMA-20 (blue) & SMA-50 (purple) curves",
                    "Interactive vertical/horizontal crosshair overlay with mousemove HUD tooltip (#hudDate, #hudPrice, #hudSma20, #hudSma50)",
                    "Period summary stats: #periodMin, #periodMax, #periodReturn",
                ],
            },
            "investment_decision_summary_tabs": {
                "switcher": "switchSummaryTab(tabId)",
                "tabs": {
                    "tab-verdict": "Executive answer to 'Should you invest in <Company>?', decision tag, rationale, execution window, and 3 clickable summary cards.",
                    "tab-sma": "SMA Structural Patterns: Golden/Death cross tag, Current Price vs SMA-20 vs SMA-50 cards, narrative, and actionable rule.",
                    "tab-rsi": "RSI-14 Oscillator & Entry Timing: 3-zone color gauge (0-30 Oversold, 30-70 Expansion, 70-100 Overbought), movable marker pin, timing verdict.",
                    "tab-groundedness": "Model Groundedness & Capital Safety Audit: Groundedness %, Volatility %, Max Drawdown %, zero-hallucination audit narrative.",
                },
            },
        },
        "compare_stocks_view": {
            "popular_pairs": [
                "AAPL vs MSFT",
                "TCS.NS vs INFY.NS",
                "NVDA vs AMD",
                "GOOGL vs META",
                "RELIANCE.NS vs TCS.NS",
            ],
            "behavior": "Runs parallel fetch('/api/analyze') via Promise.all for Stock A (cyan) & Stock B (purple) and builds side-by-side cards + 13-row Head-to-Head Matrix.",
        },
        "analysis_history_view": {
            "behavior": "Polls GET /api/history every 10 seconds, renders up to 10 recent analyses, and supports 1-click Re-Analyze via sessionStorage 'quickTicker'.",
        },
    },

    # =========================================================================
    # 9. RUN COMMANDS, ENVIRONMENT & KNOWN CAVEATS
    # =========================================================================
    "operations_and_caveats": {
        "python_interpreter": r".\venv\Scripts\python.exe (Python 3.13; system python lacks yfinance/fastapi)",
        "windows_shell_rules": "Use Windows PowerShell syntax (use ';' instead of '&&' when chaining commands).",
        "run_fastapi_dev": r".\venv\Scripts\python.exe -m uvicorn fastapi_app:app --host 127.0.0.1 --port 8000 --reload",
        "run_fastapi_direct": r".\venv\Scripts\python.exe fastapi_app.py",
        "run_cli_demo": r".\venv\Scripts\python.exe -m src.demo_cli",
        "run_streamlit": r".\venv\Scripts\python.exe -m streamlit run streamlit_app.py",
        "environment_variables": {
            "GEMINI_API_KEY": "Optional. Enables live Google Gemini generation in src/core/utils.py (otherwise uses deterministic fallback).",
            "GOOGLE_API_KEY": "Optional alias for GEMINI_API_KEY.",
            "STITCH_API_KEY": "Optional. Used by Stitch MCP proxy in .mcp.json and .agent/mcp_config.json.",
            "PORT": "Optional server port override for fastapi_app.py main() (defaults to 8000).",
        },
        "known_limitations_and_technical_debt": [
            "Duplicate yfinance call in /api/analyze: run_orchestrator() calls run_data_agent(), and analyze_stock() calls run_data_agent() a second time to get prices/volumes/fundamentals.",
            "Freshness score in src/agents/grounding_agent.py (_calculate_freshness_score) is currently a static placeholder returning 0.95.",
            "History buffer (_history deque) is in-memory only; restarting the FastAPI server clears Analysis History.",
            "Topbar market indices (S&P 500, NIFTY, NASDAQ, VIX) and sidebar '14ms latency' badge in render_uniform_shell are static display badges, whereas stock charts/KPIs/tables are live yfinance data.",
            "External CDNs (Tailwind CSS, Google Fonts, Material Symbols) require internet access in the user's browser for full styling/icons.",
            "streamlit_app.py still contains a TODO placeholder for its price chart block (line 86-87); fastapi_app.py is the primary, feature-complete UI.",
            "In src/agents/analysis_agent.py (line 37), prompt strings format prices with '$' even for non-USD tickers; fastapi_app.py overrides analysis.summary with currency-aware build_investment_summary() output.",
        ],
    },
}


def get_project_knowledge() -> Dict[str, Any]:
    """Return the complete structured project knowledge dictionary."""
    return PROJECT_KNOWLEDGE


def get_section(section_name: str) -> Any:
    """Retrieve a specific section from PROJECT_KNOWLEDGE by key."""
    if section_name not in PROJECT_KNOWLEDGE:
        available = ", ".join(PROJECT_KNOWLEDGE.keys())
        raise KeyError(f"Unknown section '{section_name}'. Available sections: {available}")
    return PROJECT_KNOWLEDGE[section_name]


def list_sections() -> List[str]:
    """Return all top-level knowledge sections available in this module."""
    return list(PROJECT_KNOWLEDGE.keys())


def print_agent_brief(as_json: bool = False) -> None:
    """Print either full JSON knowledge or a structured human/agent briefing."""
    if as_json:
        print(json.dumps(PROJECT_KNOWLEDGE, indent=2, ensure_ascii=False))
        return

    ident = PROJECT_KNOWLEDGE["identity"]
    cfg = PROJECT_KNOWLEDGE["configuration"]
    routes = PROJECT_KNOWLEDGE["fastapi_application"]["routes"]

    print(f"=== {ident['project_name']} (v{ident['fastapi_app_version']}) ===")
    print(f"Root: {PROJECT_ROOT_PATH}")
    print(f"Primary Entrypoint: {ident['primary_entrypoint']}")
    print("\nActive UI & API Routes:")
    for route, desc in routes.items():
        summary = desc if isinstance(desc, str) else "Analyzes ticker via multi-agent pipeline"
        print(f"  - {route}: {summary}")

    print("\nPipeline Agents:")
    for agent_name in ("orchestrator", "data_agent", "analysis_agent", "risk_agent", "grounding_agent"):
        fn = PROJECT_KNOWLEDGE["agent_pipeline"][agent_name]["function"]
        print(f"  - {agent_name}: {fn}")

    print("\nKey Indicator Defaults:")
    print(
        f"  SMA Short={cfg['SMA_SHORT_PERIOD']}, SMA Long={cfg['SMA_LONG_PERIOD']}, "
        f"RSI={cfg['RSI_PERIOD']}, Vol Low/High={cfg['VOLATILITY_LOW']}/{cfg['VOLATILITY_HIGH']}"
    )

    print("\nSections available via agent.get_section(name):")
    print("  " + ", ".join(list_sections()))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Inspect complete project knowledge for Multi Agent Stock Analysis System."
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Output the complete knowledge dictionary as formatted JSON.",
    )
    parser.add_argument(
        "--section",
        type=str,
        default=None,
        help="Print a single section as JSON (e.g., agent_pipeline, fastapi_application).",
    )
    args = parser.parse_args()

    if args.section:
        print(json.dumps(get_section(args.section), indent=2, ensure_ascii=False))
    else:
        print_agent_brief(as_json=args.json)
