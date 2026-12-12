
import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import time
from datetime import datetime

# ==========================================
# TRADO AI — CINEMATIC EDITION
# Educational demo dashboard only
# ==========================================

st.set_page_config(
    page_title="TRADO AI | Cinematic Edition",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ------------------------------------------
# SESSION STATE
# ------------------------------------------

if "intro_seen" not in st.session_state:
    st.session_state.intro_seen = False

if "refresh_count" not in st.session_state:
    st.session_state.refresh_count = 0

# ------------------------------------------
# CINEMATIC CSS
# ------------------------------------------

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;500;600;700;800&family=Rajdhani:wght@400;500;600;700&display=swap');

.stApp {
    background:
        radial-gradient(circle at 50% 0%, #102c35 0%, #071117 42%, #03080d 100%);
    color: #e9ffff;
    font-family: 'Rajdhani', sans-serif;
}

header[data-testid="stHeader"] {
    background: transparent;
}

.block-container {
    padding-top: 1.5rem;
    padding-bottom: 3rem;
}

section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #091820, #050b10);
    border-right: 1px solid #17404a;
}

h1, h2, h3 {
    font-family: 'Orbitron', sans-serif !important;
}

.hero {
    text-align: center;
    padding: 35px 15px;
    border: 1px solid #1b5961;
    border-radius: 20px;
    background: linear-gradient(135deg, #0a2028, #071117, #102b32);
    box-shadow: 0 0 35px #00e5ff20;
    animation: fadeIn 1.5s ease;
}

.hero-title {
    font-family: 'Orbitron', sans-serif;
    font-size: clamp(32px, 5vw, 58px);
    font-weight: 800;
    letter-spacing: 9px;
    color: #eaffff;
    text-shadow: 0 0 12px #00e5ff, 0 0 30px #00e5ff88;
}

.hero-subtitle {
    color: #65dce7;
    letter-spacing: 5px;
    font-size: 14px;
}

.reactor {
    width: 100px;
    height: 100px;
    margin: 15px auto 25px auto;
    border-radius: 50%;
    border: 3px solid #00e5ff;
    box-shadow: 0 0 15px #00e5ff, inset 0 0 20px #00e5ff;
    position: relative;
    animation: rotate 5s linear infinite, pulse 2s ease-in-out infinite;
}

.reactor:before {
    content: "";
    position: absolute;
    inset: 12px;
    border: 3px dashed #7fffff;
    border-radius: 50%;
}

.reactor:after {
    content: "";
    position: absolute;
    inset: 29px;
    border-radius: 50%;
    background: #00e5ff;
    box-shadow: 0 0 25px #00e5ff;
}

.scanline {
    height: 3px;
    width: 100%;
    background: #00e5ff;
    box-shadow: 0 0 12px #00e5ff;
    animation: scan 3s linear infinite;
    margin: 15px 0;
}

@keyframes rotate {
    from { transform: rotate(0deg); }
    to { transform: rotate(360deg); }
}

@keyframes pulse {
    0%, 100% { box-shadow: 0 0 12px #00e5ff; }
    50% { box-shadow: 0 0 35px #00e5ff; }
}

@keyframes scan {
    0% { transform: translateY(0); opacity: .2; }
    50% { opacity: 1; }
    100% { transform: translateY(0); opacity: .2; }
}

@keyframes fadeIn {
    from { opacity: 0; transform: translateY(20px); }
    to { opacity: 1; transform: translateY(0); }
}

.metric-card {
    background: linear-gradient(145deg, #10242d, #09141b);
    border: 1px solid #1c5360;
    border-radius: 14px;
    padding: 18px;
    box-shadow: 0 0 15px #00e5ff12;
    animation: fadeIn 1s ease;
}

.metric-label {
    color: #7ebdc5;
    font-size: 13px;
    letter-spacing: 2px;
}

.metric-value {
    color: #eaffff;
    font-family: 'Orbitron', sans-serif;
    font-size: 24px;
    margin-top: 8px;
}

.status {
    color: #00e5a0;
    font-family: 'Orbitron', sans-serif;
    font-size: 12px;
    letter-spacing: 2px;
}

div.stButton > button {
    background: linear-gradient(90deg, #007c91, #00c8d9);
    color: white;
    border: 0;
    border-radius: 9px;
    font-family: 'Orbitron', sans-serif;
    font-weight: 600;
    transition: .3s;
}

div.stButton > button:hover {
    box-shadow: 0 0 20px #00e5ff;
    transform: scale(1.02);
}

div[data-testid="stTabs"] button {
    font-family: 'Orbitron', sans-serif;
}

footer {
    visibility: hidden;
}
</style>
""", unsafe_allow_html=True)

# ------------------------------------------
# INTRO SCREEN
# ------------------------------------------

if not st.session_state.intro_seen:
    st.markdown("""
    <div class="hero">
        <div class="reactor"></div>
        <div class="hero-title">TRADO AI</div>
        <div class="hero-subtitle">NEXT GENERATION MARKET INTELLIGENCE</div>
        <div class="scanline"></div>
        <p class="status">SYSTEM INITIALIZED • CINEMATIC MODE</p>
        <p style="color:#8baeb5;">Your market dashboard is ready.</p>
    </div>
    """, unsafe_allow_html=True)

    if st.button("ENTER TRADO AI", use_container_width=True):
        st.session_state.intro_seen = True
        st.rerun()

    st.stop()

# ------------------------------------------
# SIDEBAR
# ------------------------------------------

with st.sidebar:
    st.markdown("## ⚡ TRADO AI")
    st.caption("CINEMATIC CONTROL CENTER")
    st.markdown("---")

    market = st.selectbox(
        "SELECT DEMO MARKET",
        ["EUR/USD", "GBP/USD", "USD/JPY", "XAU/USD", "USOIL", "BTC/USD"]
    )

    timeframe = st.selectbox(
        "TIMEFRAME",
        ["1 Minute", "5 Minutes", "15 Minutes", "1 Hour", "4 Hours"]
    )

    chart_points = st.slider(
        "CHART DATA POINTS",
        min_value=30,
        max_value=200,
        value=100,
        step=10
    )

    show_ma = st.checkbox("Show moving averages", value=True)
    show_rsi = st.checkbox("Show RSI panel", value=True)

    if st.button("⟳ REFRESH DEMO DATA", use_container_width=True):
        st.session_state.refresh_count += 1
        st.rerun()

    st.markdown("---")
    st.markdown("### SYSTEM STATUS")
    st.markdown('<p class="status">● ONLINE</p>', unsafe_allow_html=True)
    st.caption("Educational simulation — not connected to a broker.")
    st.caption("Market prices below are synthetic demo data.")

# ------------------------------------------
# DEMO DATA GENERATOR
# ------------------------------------------

def make_demo_data(symbol, interval, count, refresh):
    seed = (
        sum(ord(char) for char in symbol)
        + sum(ord(char) for char in interval)
        + refresh
    )
    rng = np.random.default_rng(seed)

    base_prices = {
        "EUR/USD": 1.0800,
        "GBP/USD": 1.2700,
        "USD/JPY": 150.00,
        "XAU/USD": 2650.00,
        "USOIL": 70.00,
        "BTC/USD": 95000.00
    }

    base = base_prices[symbol]

    interval_minutes = {
        "1 Minute": 1,
        "5 Minutes": 5,
        "15 Minutes": 15,
        "1 Hour": 60,
        "4 Hours": 240
    }

    step = interval_minutes[interval]
    end_time = pd.Timestamp.now().floor("min")
    dates = pd.date_range(
        end=end_time,
        periods=count,
        freq=f"{step}min"
    )

    volatility = base * 0.0008
    changes = rng.normal(0, volatility, count)

    close = base + np.cumsum(changes)
    open_price = np.concatenate(([base], close[:-1]))

    high = np.maximum(open_price, close) + rng.uniform(
        0, volatility * 0.7, count
    )
    low = np.minimum(open_price, close) - rng.uniform(
        0, volatility * 0.7, count
    )

    volume = rng.integers(100, 1500, count)

    return pd.DataFrame({
        "Time": dates,
        "Open": open_price,
        "High": high,
        "Low": low,
        "Close": close,
        "Volume": volume
    })

# ------------------------------------------
# INDICATORS
# ------------------------------------------

def calculate_rsi(series, period=14):
    delta = series.diff()

    gain = delta.clip(lower=0)
    loss = -delta.clip(upper=0)

    avg_gain = gain.ewm(
        alpha=1 / period,
        min_periods=period,
        adjust=False
    ).mean()

    avg_loss = loss.ewm(
        alpha=1 / period,
        min_periods=period,
        adjust=False
    ).mean()

    rs = avg_gain / avg_loss.replace(0, np.nan)
    rsi = 100 - (100 / (1 + rs))

    return rsi.fillna(50)

# ------------------------------------------
# HEADER
# ------------------------------------------

st.markdown("""
<div class="hero">
    <div class="reactor"></div>
    <div class="hero-title">TRADO AI</div>
    <div class="hero-subtitle">CINEMATIC MARKET COMMAND CENTER</div>
    <div class="scanline"></div>
    <p class="status">● SYSTEM ONLINE</p>
</div>
""", unsafe_allow_html=True)

st.write("")

col_a, col_b = st.columns([3, 1])

with col_a:
    st.markdown(f"## {market} ANALYSIS")

with col_b:
    st.markdown(
        f'<p class="status">● DEMO MODE</p>',
        unsafe_allow_html=True
    )

st.caption(
    "Synthetic market simulation. This dashboard does not display live broker prices."
)

# ------------------------------------------
# BUILD DATA
# ------------------------------------------

df = make_demo_data(
    market,
    timeframe,
    chart_points,
    st.session_state.refresh_count
)

df["MA 9"] = df["Close"].rolling(9).mean()
df["MA 21"] = df["Close"].rolling(21).mean()
df["RSI"] = calculate_rsi(df["Close"])

last_price = df["Close"].iloc[-1]
previous_price = df["Close"].iloc[-2]
change = last_price - previous_price
change_percent = (change / previous_price) * 100

# ------------------------------------------
# METRIC CARDS
# ------------------------------------------

m1, m2, m3, m4 = st.columns(4)

def metric_card(column, label, value):
    with column:
        st.markdown(
            f"""
            <div class="metric-card">
                <div class="metric-label">{label}</div>
                <div class="metric-value">{value}</div>
            </div>
            """,
            unsafe_allow_html=True
        )

metric_card(m1, "DEMO PRICE", f"{last_price:,.4f}")
metric_card(m2, "CHANGE", f"{change:+.4f}")
metric_card(m3, "CHANGE %", f"{change_percent:+.3f}%")
metric_card(m4, "RSI", f"{df['RSI'].iloc[-1]:.1f}")

st.write("")

# ------------------------------------------
# CHART
# ------------------------------------------

chart_tab, indicator_tab, system_tab = st.tabs([
    "📊 MARKET CHART",
    "⚙️ INDICATORS",
    "🖥️ SYSTEM"
])

with chart_tab:
    st.markdown("### MARKET MOVEMENT")

    fig = go.Figure()

    fig.add_trace(go.Candlestick(
        x=df["Time"],
        open=df["Open"],
        high=df["High"],
        low=df["Low"],
        close=df["Close"],
        name="Demo candles",
        increasing_line_color="#00e5a0",
        decreasing_line_color="#ff496c"
    ))

    if show_ma:
        fig.add_trace(go.Scatter(
            x=df["Time"],
            y=df["MA 9"],
            name="MA 9",
            line=dict(color="#00e5ff", width=1.5)
        ))

        fig.add_trace(go.Scatter(
            x=df["Time"],
            y=df["MA 21"],
            name="MA 21",
            line=dict(color="#ffbf47", width=1.5)
        ))

    fig.update_layout(
        template="plotly_dark",
        height=520,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(3,12,18,1)",
        xaxis_rangeslider_visible=False,
        margin=dict(l=10, r=10, t=25, b=10),
        legend=dict(orientation="h", y=1.08),
        font=dict(color="#c8faff")
    )

    st.plotly_chart(fig, use_container_width=True)

    st.caption(
        "All candles and prices are generated for demonstration. "
        "They are not live market data."
    )

with indicator_tab:
    st.markdown("### RELATIVE STRENGTH INDEX")

    rsi_fig = go.Figure()

    rsi_fig.add_trace(go.Scatter(
        x=df["Time"],
        y=df["RSI"],
        name="RSI",
        line=dict(color="#00e5ff", width=2)
    ))

    rsi_fig.add_hline(
        y=70,
        line_dash="dash",
        line_color="#ff496c",
        annotation_text="70"
    )

    rsi_fig.add_hline(
        y=30,
        line_dash="dash",
        line_color="#00e5a0",
        annotation_text="30"
    )

    rsi_fig.update_layout(
        template="plotly_dark",
        height=350,
        yaxis=dict(range=[0, 100]),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(3,12,18,1)"
    )

    st.plotly_chart(rsi_fig, use_container_width=True)

    current_rsi = df["RSI"].iloc[-1]

    if current_rsi >= 70:
        st.warning("Demo RSI is in the traditionally overbought range.")
    elif current_rsi <= 30:
        st.warning("Demo RSI is in the traditionally oversold range.")
    else:
        st.info("Demo RSI is between 30 and 70.")

    st.caption(
        "RSI is an educational indicator, not a prediction or instruction to trade."
    )

    st.markdown("### MOVING AVERAGES")
    st.write(f"MA 9: {df['MA 9'].iloc[-1]:,.4f}")
    st.write(f"MA 21: {df['MA 21'].iloc[-1]:,.4f}")

with system_tab:
    st.markdown("### TRADO SYSTEM INFORMATION")

    st.write("**Application:** TRADO AI Cinematic Edition")
    st.write("**Interface:** Streamlit")
    st.write("**Display mode:** Cinematic dark interface")
    st.write("**Data source:** Synthetic demo generator")
    st.write("**Broker connection:** Not connected")
    st.write("**Automatic trading:** Disabled")

    st.markdown("---")
    st.markdown("### CURRENT SESSION")

    st.write("Selected market:", market)
    st.write("Selected timeframe:", timeframe)
    st.write("Chart points:", chart_points)
    st.write("Refresh count:", st.session_state.refresh_count)
    st.write("Local application time:", datetime.now().strftime("%Y-%m-%d %H:%M:%S"))

# ------------------------------------------
# DATA TABLE
# ------------------------------------------

with st.expander("VIEW DEMO PRICE DATA"):
    st.dataframe(
        df.tail(20).sort_values("Time", ascending=False),
        use_container_width=True
    )

# ------------------------------------------
# FOOTER
# ------------------------------------------

st.markdown("""
<br>
<div style="
    text-align:center;
    color:#4f929b;
    padding:20px;
    border-top:1px solid #17404a;
    font-family:Orbitron;
    letter-spacing:3px;
">
    TRADO AI • CINEMATIC EDITION
    <br><br>
    <span style="font-size:10px;letter-spacing:1px;">
        EDUCATIONAL DEMO • NOT FINANCIAL ADVICE • NO LIVE TRADING
    </span>
</div>
""", unsafe_allow_html=True)

