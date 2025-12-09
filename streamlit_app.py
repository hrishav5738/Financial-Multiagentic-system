"""
Streamlit UI for the Financial Agentic System.
"""
import streamlit as st
import pandas as pd  # reserved for future charts
import plotly.graph_objects as go

from src.core.schemas import UserRequest
from src.agents.orchestrator import run_orchestrator
from src.core.utils import format_currency, format_percentage

st.set_page_config(page_title="Financial Agentic System", page_icon="📈", layout="wide")

st.title("📈 Financial Decision Support System")
st.markdown("*Multi-agent AI-powered financial analysis*")

# Sidebar inputs
with st.sidebar:
    st.header("⚙️ Configuration")
    
    ticker = st.text_input(
        "Ticker Symbol",
        value="AAPL",
        help="E.g., AAPL, GOOGL, MSFT, RELIANCE.NS"
    ).upper()
    period = st.selectbox("Time Period", ["3mo", "6mo", "1y"], index=1)
    risk_pref = st.selectbox("Risk Preference", ["low", "medium", "high"], index=1)
    
    analyze_btn = st.button("🚀 Run Analysis", type="primary", use_container_width=True)

# Main content
if analyze_btn:
    with st.spinner(f"Analyzing {ticker}..."):
        request = UserRequest(ticker=ticker, period=period, risk_preference=risk_pref)
        response = run_orchestrator(request)
    
    if not response.success:
        st.error(f"❌ {response.error_message}")
    else:
        # Guard against None analysis/risk/grounding just in case
        analysis = response.analysis
        risk = response.risk
        grounding = response.grounding

        # Currency (INR, USD, etc.)
        currency_code = response.currency or "USD"

        # =========================
        # Summary metrics row
        # =========================
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("Latest Price", format_currency(response.latest_price, currency_code))
        
        with col2:
            trend_label = analysis.trend.upper() if analysis is not None else "N/A"
            st.metric("Trend", trend_label)
        
        with col3:
            risk_level = risk.risk_level if risk is not None else "Unknown"
            risk_color = {"Low": "🟢", "Medium": "🟡", "High": "🔴"}
            st.metric(
                "Risk Level",
                f"{risk_color.get(risk_level, '')} {risk_level}"
            )
        
        with col4:
            if grounding is not None:
                score = grounding.groundedness_score
                color = "🟢" if score >= 80 else "🟡" if score >= 60 else "🔴"
                st.metric("Groundedness", f"{color} {score}/100")
            else:
                st.metric("Groundedness", "N/A")
        
        st.divider()
        
        # =========================
        # Two column layout
        # =========================
        col_left, col_right = st.columns([1, 1])
        
        # ---------- LEFT: Price + Technicals + Momentum Bar ----------
        with col_left:
            st.subheader("📊 Price Chart")
            # TODO: Replace with actual price chart using historical data
            st.info("📉 Chart visualization will show historical prices and SMAs (to be implemented).")
            
            st.subheader("🔍 Technical Indicators")
            if analysis is not None:
                if analysis.sma_20 is not None:
                    st.write(f"**20-day SMA:** {format_currency(analysis.sma_20, currency_code)}")
                else:
                    st.write("**20-day SMA:** N/A")
                
                if analysis.sma_50 is not None:
                    st.write(f"**50-day SMA:** {format_currency(analysis.sma_50, currency_code)}")
                else:
                    st.write("**50-day SMA:** N/A")
                
                if analysis.rsi is not None:
                    st.write(f"**RSI (14):** {analysis.rsi:.1f}")
                else:
                    st.write("**RSI (14):** N/A")
                
                st.write(f"**Momentum:** {analysis.momentum_description}")

                # -------------------------
                # Momentum Strength Bar
                # -------------------------
                st.subheader("⚡ Momentum Strength")
                if analysis.rsi is not None:
                    # Simple mapping: strongest around RSI = 50, weaker at extremes
                    rsi = analysis.rsi
                    momentum_strength = max(0, min(100, 100 - abs(50 - rsi) * 2))  # 0–100

                    mom_fig = go.Figure(
                        data=[go.Bar(
                            x=["Momentum"],
                            y=[momentum_strength],
                            marker_color="#3498db",
                            text=[f"{momentum_strength:.1f}%"],
                            textposition="auto"
                        )]
                    )
                    mom_fig.update_yaxes(range=[0, 100], title="Strength (0–100)")
                    mom_fig.update_layout(
                        height=250,
                        margin=dict(l=40, r=40, t=40, b=40),
                    )
                    st.plotly_chart(mom_fig, use_container_width=True)
                else:
                    st.info("Momentum bar not available (RSI missing).")

            else:
                st.warning("No analysis data available.")
        
        # ---------- RIGHT: Text Analysis + Risk Visuals ----------
        with col_right:
            st.subheader("📝 Analysis Summary")
            if analysis is not None:
                st.write(analysis.summary)
            else:
                st.write("No analysis summary available.")
            
            st.subheader("⚠️ Risk Assessment")
            if risk is not None:
                st.write(risk.explanation)
                
                with st.expander("📊 Risk Metrics"):
                    st.write(f"**Volatility:** {format_percentage(risk.volatility)}")
                    st.write(f"**Maximum Drawdown:** {format_percentage(risk.max_drawdown)}")
            else:
                st.write("No risk assessment available.")
            
            # -------------------------
            # Risk vs Safety Donut + Gauge
            # -------------------------
            if risk is not None and grounding is not None:
                st.subheader("🛡️ Risk vs Safety Profile")

                # Compute safety score (0–100)
                safety_score = (
                    grounding.data_match_score * 0.30 +
                    grounding.consistency_score * 0.25 +
                    grounding.freshness_score * 0.15 +
                    (1 - risk.volatility) * 100 * 0.15 +
                    (1 - abs(risk.max_drawdown)) * 100 * 0.15
                )
                safety_score = max(0, min(100, safety_score))
                risk_score = 100 - safety_score

                # Layout: Donut and Gauge side by side
                donut_col, gauge_col = st.columns(2)

                # Donut Chart
                with donut_col:
                    donut_fig = go.Figure(
                        data=[go.Pie(
                            labels=["Safety", "Risk"],
                            values=[safety_score, risk_score],
                            hole=0.55,
                            marker=dict(colors=["#2ecc71", "#e74c3c"]),  # green, red
                            textinfo="label+percent"
                        )]
                    )
                    donut_fig.update_layout(
                        showlegend=True,
                        margin=dict(l=20, r=20, t=40, b=20),
                        height=300,
                    )
                    st.plotly_chart(donut_fig, use_container_width=True)

                # Risk Gauge / Speedometer
                with gauge_col:
                    gauge_fig = go.Figure(
                        go.Indicator(
                            mode="gauge+number",
                            value=risk_score,
                            title={'text': "Risk Level (0–100)"},
                            gauge={
                                'axis': {'range': [0, 100]},
                                'bar': {'color': "#e74c3c"},
                                'steps': [
                                    {'range': [0, 33], 'color': "#2ecc71"},   # low risk
                                    {'range': [33, 66], 'color': "#f1c40f"}, # medium
                                    {'range': [66, 100], 'color': "#e74c3c"} # high
                                ],
                            }
                        )
                    )
                    gauge_fig.update_layout(
                        margin=dict(l=20, r=20, t=40, b=20),
                        height=300,
                    )
                    st.plotly_chart(gauge_fig, use_container_width=True)
            else:
                st.info("Risk vs Safety visuals not available (missing data).")
        
        # =========================
        # Groundedness details
        # =========================
        st.divider()
        st.subheader("🎯 Groundedness Breakdown")
        
        if grounding is not None:
            col_g1, col_g2, col_g3 = st.columns(3)
            
            with col_g1:
                st.metric("Data Match", f"{grounding.data_match_score}/100")
            with col_g2:
                st.metric("Consistency", f"{grounding.consistency_score}/100")
            with col_g3:
                st.metric("Freshness", f"{grounding.freshness_score}/100")
            
            st.info(grounding.explanation)
        else:
            st.info("Groundedness details not available for this run.")

else:
    st.info("👈 Configure your analysis parameters in the sidebar and click 'Run Analysis'")
    
    # Show example
    with st.expander("ℹ️ How it works"):
        st.markdown("""
        This system uses a **multi-agent architecture** to analyze stocks:
        
        1. **Data Agent** - Fetches real-time market data  
        2. **Analysis Agent** - Performs technical analysis (SMA, RSI, trends)  
        3. **Risk Agent** - Assesses volatili
                    ty and drawdown  
        4. **Grounding Agent** - Validates response accuracy  
        5. **Orchestrator** - Coordinates all agents
        
        Each agent specializes in one task, making the system modular and extensible.
        """)
