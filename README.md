# Multi-Agent Stock Analysis System 🚀

An institutional-grade, autonomous financial intelligence platform built with Python, FastAPI, and modular multi-agent orchestration. The system coordinates five specialized AI/quant agents to fetch real-time market data, compute multi-frequency technical indicators, evaluate capital risk profiles, verify factuality against official filings, and synthesize clear investment decisions.

🌐 **Live Web App:** [https://financial-multiagentic-system.vercel.app](https://financial-multiagentic-system.vercel.app)
- **Stock Analysis:** [https://financial-multiagentic-system.vercel.app/stock-analysis](https://financial-multiagentic-system.vercel.app/stock-analysis)
- **Compare Stocks:** [https://financial-multiagentic-system.vercel.app/compare-stocks](https://financial-multiagentic-system.vercel.app/compare-stocks)
- **Analysis History:** [https://financial-multiagentic-system.vercel.app/analysis-history](https://financial-multiagentic-system.vercel.app/analysis-history)

---

## 🌟 Key Features

- **5-Agent Autonomous Swarm**: Coordinated execution pipeline with strict zero-hallucination validation gates.
- **Investment Decision & Technical Summary**: Plain-English actionable recommendations (*BUY*, *ACCUMULATE ON DIPS*, *HOLD / MONITOR*, *AVOID*) driven by mathematical indicator convergence.
- **Interactive Technical Trajectory Chart**: Multi-frequency price curve featuring dynamic timeline dates (months and years), Y-axis price scales, SMA-20 & SMA-50 envelopes, interactive crosshair tracking, and a real-time HUD tooltip.
- **Comprehensive Technical Breakdown**:
  - **SMA Analysis**: 20-day vs. 50-day moving average slopes, Golden Cross / Death Cross detection, and pullback entry rules.
  - **RSI Momentum & Timing**: 14-day Relative Strength Index with interactive visual gauge bars and trade execution timing advice.
  - **Model Groundedness & Risk Audit**: Fact-checking against exchange data and regulatory filings, historical drawdown limits, and annualized volatility calculation.
- **Compare Stocks View**: Side-by-side comparative analysis of multiple securities across price action, momentum, volatility, and grounded confidence.
- **Analysis History**: In-memory audit trail of the last 10 analyzed securities with quick re-inspection.
- **Theme Support**: Seamless Dark Mode and Light Mode switching with persistent local storage.
- **Hardened Security**: Rigorous ticker sanitization, parameter whitelisting, secure CORS configuration, and HTTP security response headers (`nosniff`, `SAMEORIGIN`).

---

## 🏗️ Architecture & Agent Swarm

The system uses a sequential and parallel agent execution topology managed by the **Orchestrator Agent**:

```
                         ┌───────────────────────┐
                         │      User Request     │
                         │ (Ticker, Period, Risk)│
                         └───────────┬───────────┘
                                     │
                                     ▼
                         ┌───────────────────────┐
                         │   Orchestrator Agent  │
                         └───────────┬───────────┘
                                     │
                                     ▼
                         ┌───────────────────────┐
                         │       Data Agent      │ ◄── Yahoo Finance API
                         │(Prices, Volumes, Info)│ 
                         └───────────┬───────────┘
                                     │
                    ┌────────────────┴────────────────┐
                    ▼                                 ▼
         ┌───────────────────────┐        ┌───────────────────────┐
         │     Analysis Agent    │        │       Risk Agent      │
         │ (SMA-20, SMA-50, RSI) │        │ (Volatility, Max DD)  │
         └───────────┬───────────┘        └───────────┬───────────┘
                    └────────────────┬────────────────┘
                                     │
                                     ▼
                         ┌───────────────────────┐
                         │    Grounding Agent    │ ◄── Fact-Check Gate
                         │ (Zero-Hallucination)  │
                         └───────────┬───────────┘
                                     │
                                     ▼
                         ┌───────────────────────┐
                         │  Synthesis & Decision │
                         │ (Investment Verdict)  │
                         └───────────┬───────────┘
                                     │
                                     ▼
                         ┌───────────────────────┐
                         │  FastAPI Dashboard UI │
                         └───────────────────────┘
```

### Agent Roles & Responsibilities

| Agent | Module | Primary Function | Output Artifact |
| :--- | :--- | :--- | :--- |
| **Orchestrator Agent** | `src/agents/orchestrator.py` | Pipeline controller; synchronizes data flow between sub-agents and constructs final investment thesis. | `OrchestratorResponse` |
| **Data Agent** | `src/agents/data_agent.py` | Ingests market quotes, volume history, and corporate metadata via Yahoo Finance. | `MarketData` |
| **Analysis Agent** | `src/agents/analysis_agent.py` | Computes rolling indicators (SMA-20, SMA-50, RSI-14) and trend classification. | `AnalysisResult` |
| **Risk Agent** | `src/agents/risk_agent.py` | Calculates annualized volatility, peak-to-trough maximum drawdown, and risk tiers. | `RiskResult` |
| **Grounding Agent** | `src/agents/grounding_agent.py` | Verifies generated conclusions against raw numerical quotes to eliminate AI hallucinations. | `GroundingResult` |

---

## 📁 Project Directory Structure

```
financial-agentic-system/
├── .agent/                    # Workspace agent MCP configuration
│   └── mcp_config.json
├── .env.example               # Template for environment variables
├── .gitignore                 # Protected ignore rules (credentials, cache, venv)
├── LICENSE                    # MIT License
├── README.md                  # System architecture and user guide
├── requirements.txt           # Python dependency specifications
├── fastapi_app.py             # Primary full-stack FastAPI application
├── streamlit_app.py           # Alternate Streamlit user interface
├── stitch_templates/          # Reference UI prototypes from Google Stitch
│   ├── Compare Stocks - Multi-Asset Intelligence _ FinSight AI_3837080b.html
│   └── Stock Analysis - TCS.NS _ FinSight AI_87f07dbf.html
└── src/                       # Multi-agent core source code
    ├── config.py              # System thresholds, periods, and parameters
    ├── demo_cli.py            # Terminal CLI interactive runner
    ├── agents/                # Autonomous Agent Implementations
    │   ├── orchestrator.py    # Master coordinator
    │   ├── data_agent.py      # Market data extraction
    │   ├── analysis_agent.py  # Technical quant analysis
    │   ├── risk_agent.py      # Volatility and drawdown auditor
    │   └── grounding_agent.py # Fact-check verification gate
    ├── core/                  # Schemas & Utility Layers
    │   ├── schemas.py         # Pydantic data models
    │   └── utils.py           # Trend classification and LLM client fallback
    └── data_layer/            # Algorithmic Calculations
        ├── indicators.py      # SMA, RSI, and return calculations
        ├── market_data.py     # Yahoo Finance data wrapper
        └── risk_metrics.py    # Volatility and max drawdown algorithms
```

---

## ⚡ Quick Start & Installation

### 1. Prerequisites
- **Python**: Version 3.10 or higher
- **Internet Access**: Required for fetching real-time financial quotes

### 2. Environment Setup
Clone the repository and set up a virtual environment:

```bash
# Clone the repository
git clone https://github.com/your-username/financial-agentic-system.git
cd financial-agentic-system

# Create and activate a virtual environment
python -m venv venv

# Windows (PowerShell):
.\venv\Scripts\Activate.ps1

# Linux / macOS:
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Configuration (Optional)
Copy `.env.example` to `.env` if you wish to configure live Google Gemini LLM synthesis or Stitch MCP access:

```bash
cp .env.example .env
```

*Note: The platform features a deterministic quantitative fallback engine. Even without external API keys, the system operates with full analytical accuracy.*

---

## 🖥️ Running the Application

### Option A: Modern FastAPI Web Application (Recommended)
Run the unified dashboard:

```bash
uvicorn fastapi_app:app --host 127.0.0.1 --port 8000 --reload
```

Open your browser and navigate to:
- **Stock Analysis**: [http://localhost:8000/stock-analysis](http://localhost:8000/stock-analysis)
- **Compare Stocks**: [http://localhost:8000/compare-stocks](http://localhost:8000/compare-stocks)
- **Analysis History**: [http://localhost:8000/analysis-history](http://localhost:8000/analysis-history)

### Option B: Interactive Terminal CLI
Run the terminal-based interactive analysis tool:

```bash
python -m src.demo_cli
```

### Option C: Alternate Streamlit Interface
```bash
streamlit run streamlit_app.py
```

---

## 🔒 Security & Input Validation

The system implements security standards designed for production deployment:

1. **Ticker Input Sanitization**:
   - Tickers are strictly validated against `^[A-Z0-9\.\^=_-]{1,20}$`.
   - Prevents command injection, path traversal, and malicious input handling.
2. **Parameter Whitelisting**:
   - Lookback periods are restricted to allowed intervals (`1mo`, `3mo`, `6mo`, `1y`, `2y`, `5y`, `ytd`, `max`).
   - Risk preference tiers are clamped to `low`, `medium`, or `high`.
3. **HTTP Security Headers**:
   - `X-Content-Type-Options: nosniff`
   - `X-Frame-Options: SAMEORIGIN`
   - `X-XSS-Protection: 1; mode=block`
   - `Referrer-Policy: strict-origin-when-cross-origin`
4. **Credential Isolation**:
   - Secrets and environment configuration are protected through `.gitignore` and `.env.example`.
   - Local tool and MCP configuration files (`.agent/`, `.mcp.json`) are blocked from version control.

---

## 📊 Technical Indicators Explained

- **SMA-20 & SMA-50 (Simple Moving Averages)**:
  - **Golden Cross**: Occurs when the 20-day SMA crosses above the 50-day SMA, confirming sustained bullish momentum.
  - **Death Cross**: Occurs when the 20-day SMA falls below the 50-day SMA, signaling bearish distribution.
  - **Price Position**: Evaluates whether current price is trading above both moving averages (support) or below them (overhead resistance).
- **RSI-14 (Relative Strength Index)**:
  - **Oversold (<30)**: Extreme selling exhaustion; high-probability bounce setup.
  - **Bullish Corridor (50–70)**: Sustained institutional accumulation without speculative overheating.
  - **Overbought (>70)**: Elevated mean-reversion risk; alerts investors to wait for a dip toward dynamic support.
- **Model Groundedness Score**:
  - Compares generated assertions against numerical market data feeds.
  - Enforces a zero-hallucination threshold before issuing investment verdicts.

---

## 📄 License

This project is licensed under the MIT License — see the [LICENSE](LICENSE) file for details.
