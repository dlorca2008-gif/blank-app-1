import streamlit as st

st.title("🎈 My new app")
st.write(
    "Let's start building! For help and inspiration, head over to [docs.streamlit.io](https://docs.streamlit.io/)."
)

import streamlit as st
import pandas as pd
import plotly.graph_objects as go
from datetime import datetime

# ==========================================
# OPTIONS LAB - MAIN APPLICATION
# ==========================================

st.set_page_config(
    page_title="OPTIONS LAB | Trading Terminal",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================
# DESIGN SYSTEM
# ==========================================

st.markdown("""
<style>
.stApp {
    background-color: #070B14;
    color: #E8EDF7;
}
[data-testid="stSidebar"] {
    background-color: #0B1220;
    border-right: 1px solid #1B2940;
}
.block-container {
    padding-top: 2rem;
    max-width: 1500px;
}
h1, h2, h3 {
    color: #F4F7FF !important;
}
.metric-card {
    background: linear-gradient(135deg, #101D32, #0B1424);
    border: 1px solid #203451;
    padding: 20px;
    border-radius: 12px;
}
.metric-label {
    color: #8294B0;
    font-size: 12px;
    text-transform: uppercase;
    letter-spacing: 1px;
}
.metric-value {
    color: #F3F7FF;
    font-size: 27px;
    font-weight: 700;
    margin-top: 8px;
}
.metric-note {
    color: #29C997;
    font-size: 12px;
}
.section-label {
    color: #6D91C9;
    font-size: 11px;
    letter-spacing: 2px;
    font-weight: 700;
}
div[data-testid="stMetric"] {
    background: #101A2B;
    border: 1px solid #203451;
    padding: 16px;
    border-radius: 10px;
}
</style>
""", unsafe_allow_html=True)

# ==========================================
# SIDEBAR
# ==========================================

with st.sidebar:
    st.markdown("# OPTIONS LAB")
    st.caption("PERSONAL TRADING TERMINAL")
    st.divider()

    page = st.radio(
        "WORKSPACE",
        [
            "Dashboard",
            "Contract Analyzer",
            "Greeks Lab",
            "Options Simulator",
            "Scenario Analysis",
            "Entry & Exit",
            "Trading Journal",
            "Risk Lab"
        ]
    )

    st.divider()
    st.caption("MARKET DATA")
    st.markdown("● SIMULATED DATA")
    st.caption("Market connection: Not configured")

    st.divider()
    st.caption("OPTIONS LAB v0.1")
    st.caption("Personal Quantitative Workspace")

# ==========================================
# HEADER
# ==========================================

st.markdown('<p class="section-label">TRADING ANALYTICS / OVERVIEW</p>',
            unsafe_allow_html=True)

st.title("Dashboard")
st.caption("Your personal options trading command center.")

col1, col2 = st.columns([3, 1])

with col2:
    st.markdown(
        f"<div style='text-align:right;color:#8294B0'>"
        f"{datetime.now().strftime('%d %B %Y')}<br>"
        f"<span style='color:#29C997'>● SYSTEM ONLINE</span></div>",
        unsafe_allow_html=True
    )

st.divider()

# ==========================================
# PORTFOLIO METRICS
# DEMO DATA - NOT REAL TRADES
# ==========================================

st.markdown("### Portfolio Overview")

st.caption("DEMO MODE — No real trading data has been connected.")

c1, c2, c3, c4 = st.columns(4)

with c1:
    st.metric("Net P&L", "$0.00", "No trades recorded")

with c2:
    st.metric("Open Positions", "0", "Active contracts")

with c3:
    st.metric("Closed Trades", "0", "Completed operations")

with c4:
    st.metric("Win Rate", "N/A", "Insufficient data")

st.divider()

# ==========================================
# PERFORMANCE CHART
# ==========================================

left, right = st.columns([2, 1])

with left:
    st.markdown("### Performance Analytics")
    st.caption("Portfolio performance will appear after recording trades.")

    fig = go.Figure()

    fig.add_trace(go.Scatter(
        x=[0, 1, 2, 3, 4, 5, 6],
        y=[0, 0, 0, 0, 0, 0, 0],
        mode="lines",
        line=dict(color="#398BFF", width=3),
        name="Portfolio P&L"
    ))

    fig.update_layout(
        height=320,
        paper_bgcolor="#0B1220",
        plot_bgcolor="#0B1220",
        font=dict(color="#8294B0"),
        margin=dict(l=15, r=15, t=20, b=15),
        xaxis=dict(showgrid=False, showticklabels=False),
        yaxis=dict(
            gridcolor="#1B2940",
            zerolinecolor="#40516A",
            title="P&L ($)"
        ),
        showlegend=False
    )

    st.plotly_chart(fig, use_container_width=True)

with right:
    st.markdown("### Trading Activity")

    st.markdown("""
    <div class="metric-card">
        <div class="metric-label">ACTIVE CONTRACTS</div>
        <div class="metric-value">00</div>
        <div class="metric-note">No open positions</div>
        <br>
        <div class="metric-label">RISK EXPOSURE</div>
        <div class="metric-value">$0.00</div>
        <br>
        <div class="metric-label">CAPITAL ALLOCATED</div>
        <div class="metric-value">$0.00</div>
    </div>
    """, unsafe_allow_html=True)

st.divider()

# ==========================================
# WATCHLIST
# ==========================================

st.markdown("### Options Watchlist")

watchlist = pd.DataFrame({
    "Ticker": ["NVDA", "SPY", "AAPL", "TSLA", "META"],
    "Asset": [
        "NVIDIA Corporation",
        "S&P 500 ETF",
        "Apple Inc.",
        "Tesla Inc.",
        "Meta Platforms"
    ],
    "Market Data": ["Not connected"] * 5,
    "Status": ["Awaiting data"] * 5
})

st.dataframe(
    watchlist,
    use_container_width=True,
    hide_index=True
)

st.caption(
    "OPTIONS LAB | Prices, metrics and performance are not connected "
    "to a live market provider."
)
