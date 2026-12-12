
import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from urllib.request import Request, urlopen
from urllib.parse import urlencode
import json
import os
import time

# =========================================================
# TRADO AI V8
# Educational market analysis dashboard
# Demo simulation + read-only Twelve Data market feed
# =========================================================

st.set_page_config(
    page_title="TRADO AI V8",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------------- DESIGN ----------------------------

st.markdown("""
<style>
.stApp {
    background: #070b12;
    color: #e8f3ff;
}
[data-testid="stSidebar"] {
    background: #0b1420;
    border-right: 1px solid #15334a;
}
h1, h2, h3 {
    color: #00e5ff !important;
}
.metric-card {
    background: linear-gradient(135deg,#101e30,#0b1420);
    border: 1px solid #16445c;
    border-radius: 14px;
    padding: 18px;
    text-align: center;
}
.metric-label {
    color: #8ba9bd;
    font-size: 13px;
}
.metric-value {
    color: #00e5ff;
    font-size: 25px;
    font-weight: bold;
}
.status {
    color: #00e5ff;
    font-weight: bold;
}
div.stButton > button {
    background: #00bcd4;
    color: #001018;
    border: 0;
    border-radius: 8px;
    font-weight: bold;
}
div.stButton > button:hover {
    background: #00e5ff;
    color: #001018;
}
</style>
""", unsafe_allow_html=True)

# ---------------------- HEADER ----------------------------

st.markdown("""
<div style="text-align:center;padding:18px 0 8px 0;">
    <div style="font-size:48px;">⚡</div>
    <h1 style="font-size:42px;margin:0;">TRADO AI V8</h1>
    <p style="color:#8ba9bd;">
        INTELLIGENT MARKET ANALYSIS SYSTEM
    </p>
    <p class="status">● SYSTEM ONLINE</p>
</div>
""", unsafe_allow_html=True)

# ---------------------- SIDEBAR ---------------------------

st.sidebar.markdown("# ⚡ TRADO CONTROL")

account_mode = st.sidebar.selectbox(
    "Analysis Mode",
    ["Demo Analysis", "Live Market Data"]
)

broker = st.sidebar.selectbox(
    "Broker / Platform",
    [
        "Exness",
        "MetaTrader 5",
        "IC Markets",
        "Deriv",
        "Binance",
        "Other"
    ]
)

symbol = st.sidebar.selectbox(
    "Market",
    [
        "EUR/USD",
        "GBP/USD",
        "USD/JPY",
        "XAU/USD",
        "BTC/USD",
        "ETH/USD"
    ]
)

timeframe = st.sidebar.selectbox(
    "Timeframe",
    [
        "1min",
        "5min",
        "15min",
        "30min",
        "1h",
        "4h"
    ],
    index=2
)

data_source = st.sidebar.radio(
    "Market Data Source",
    [
        "Demo Simulation",
        "Twelve Data API"
    ]
)

st.sidebar.markdown("---")
st.sidebar.markdown("### ANALYSIS ENGINES")

strategies = {
    "Moving Average": st.sidebar.checkbox(
        "Moving Average Crossover", True
    ),
    "RSI": st.sidebar.checkbox("RSI", True),
    "MACD": st.sidebar.checkbox("MACD", True),
    "Bollinger Bands": st.sidebar.checkbox(
        "Bollinger Bands", True
    ),
    "Support & Resistance": st.sidebar.checkbox(
        "Support & Resistance", True
    ),
    "Breakout": st.sidebar.checkbox("Breakout", True),
    "Trend Following": st.sidebar.checkbox(
        "Trend Following", True
    )
}

st.sidebar.markdown("---")
st.sidebar.caption("TRADO AI V8 | Educational analytics only")

# ---------------------- API KEY ---------------------------

def get_api_key():
    try:
        key = st.secrets.get("TWELVE_DATA_API_KEY", "")
        if key:
            return key
    except Exception:
        pass

    return os.environ.get("TWELVE_DATA_API_KEY", "")


# ---------------------- DEMO DATA -------------------------

def generate_demo_data(count=150):
    np.random.seed(int(time.time()) % 100000)

    changes = np.random.normal(0, 0.0015, count)
    prices = 1.10 * np.exp(np.cumsum(changes))

    close = prices
    open_prices = np.concatenate(
        ([prices[0]], prices[:-1])
    )

    high = np.maximum(open_prices, close) + np.random.uniform(
        0.0001, 0.0010, count
    )

    low = np.minimum(open_prices, close) - np.random.uniform(
        0.0001, 0.0010, count
    )

    volume = np.random.randint(100, 1000, count)

    dates = pd.date_range(
        end=pd.Timestamp.now(),
        periods=count,
        freq="15min"
    )

    return pd.DataFrame({
        "datetime": dates,
        "open": open_prices,
        "high": high,
        "low": low,
        "close": close,
        "volume": volume
    })


# ---------------------- LIVE DATA ------------------------

@st.cache_data(ttl=60)
def get_live_data(selected_symbol, selected_timeframe, api_key):
    parameters = {
        "symbol": selected_symbol,
        "interval": selected_timeframe,
        "outputsize": 150,
        "apikey": api_key,
        "timezone": "UTC"
    }

    url = (
        "https://api.twelvedata.com/time_series?"
        + urlencode(parameters)
    )

    request = Request(
        url,
        headers={"User-Agent": "TRADO-AI-V8"}
    )

    with urlopen(request, timeout=20) as response:
        result = json.loads(response.read().decode("utf-8"))

    if "values" not in result:
        message = result.get(
            "message",
            result.get("status", "Unknown API error")
        )
        raise ValueError(str(message))

    df = pd.DataFrame(result["values"])

    df["datetime"] = pd.to_datetime(
        df["datetime"],
        errors="coerce"
    )

    for column in ["open", "high", "low", "close", "volume"]:
        if column in df.columns:
            df[column] = pd.to_numeric(
                df[column],
                errors="coerce"
            )
        else:
            df[column] = 0

    df = df.dropna(subset=["datetime", "close"])
    df = df.sort_values("datetime").reset_index(drop=True)

    return df


# ---------------------- LOAD MARKET DATA -----------------

st.markdown("## MARKET COMMAND CENTRE")

try:
    if data_source == "Twelve Data API":
        api_key = get_api_key()

        if not api_key:
            st.error(
                "API key missing. Add TWELVE_DATA_API_KEY "
                "to your Streamlit Secrets."
            )
            st.stop()

        market_data = get_live_data(
            symbol,
            timeframe,
            api_key
        )

        data_status = "LIVE READ-ONLY DATA"

    else:
        market_data = generate_demo_data()
        data_status = "DEMO SIMULATION"

except Exception as error:
    st.error(f"Market data could not be loaded: {error}")
    st.info(
        "Check your API key, internet connection, "
        "symbol and API usage limits."
    )
    st.stop()

if len(market_data) < 30:
    st.error("Not enough market data for reliable indicator calculations.")
    st.stop()

# ---------------------- INDICATORS ------------------------

def calculate_indicators(df):
    df = df.copy()

    df["SMA20"] = df["close"].rolling(20).mean()
    df["SMA50"] = df["close"].rolling(50).mean()

    df["EMA12"] = df["close"].ewm(
        span=12, adjust=False
    ).mean()

    df["EMA26"] = df["close"].ewm(
        span=26, adjust=False
    ).mean()

    df["MACD"] = df["EMA12"] - df["EMA26"]

    df["MACD_SIGNAL"] = df["MACD"].ewm(
        span=9, adjust=False
    ).mean()

    delta = df["close"].diff()

    gains = delta.clip(lower=0)
    losses = -delta.clip(upper=0)

    average_gain = gains.rolling(14).mean()
    average_loss = losses.rolling(14).mean()

    relative_strength = (
        average_gain / average_loss.replace(0, np.nan)
    )

    df["RSI"] = 100 - (
        100 / (1 + relative_strength)
    )

    df["RSI"] = df["RSI"].fillna(50)

    df["BB_MIDDLE"] = df["close"].rolling(20).mean()
    deviation = df["close"].rolling(20).std()

    df["BB_UPPER"] = df["BB_MIDDLE"] + (2 * deviation)
    df["BB_LOWER"] = df["BB_MIDDLE"] - (2 * deviation)

    df["RESISTANCE"] = df["high"].rolling(20).max()
    df["SUPPORT"] = df["low"].rolling(20).min()

    return df


market_data = calculate_indicators(market_data)

latest = market_data.iloc[-1]
previous = market_data.iloc[-2]

current_price = float(latest["close"])
previous_price = float(previous["close"])

price_change = (
    (current_price - previous_price)
    / previous_price * 100
) if previous_price else 0

# ---------------------- METRICS ---------------------------

c1, c2, c3, c4 = st.columns(4)

with c1:
    st.markdown(
        f"""<div class="metric-card">
        <div class="metric-label">MARKET</div>
        <div class="metric-value">{symbol}</div>
        </div>""",
        unsafe_allow_html=True
    )

with c2:
    st.markdown(
        f"""<div class="metric-card">
        <div class="metric-label">LAST PRICE</div>
        <div class="metric-value">{current_price:.5f}</div>
        </div>""",
        unsafe_allow_html=True
    )

with c3:
    st.markdown(
        f"""<div class="metric-card">
        <div class="metric-label">PRICE CHANGE</div>
        <div class="metric-value">{price_change:+.2f}%</div>
        </div>""",
        unsafe_allow_html=True
    )

with c4:
    st.markdown(
        f"""<div class="metric-card">
        <div class="metric-label">DATA SOURCE</div>
        <div class="metric-value" style="font-size:17px;">
        {data_status}
        </div></div>""",
        unsafe_allow_html=True
    )

st.write("")

# ---------------------- PRICE CHART ----------------------

st.markdown("## LIVE MARKET CHART")

fig = go.Figure()

fig.add_trace(go.Candlestick(
    x=market_data["datetime"],
    open=market_data["open"],
    high=market_data["high"],
    low=market_data["low"],
    close=market_data["close"],
    name="Price"
))

fig.add_trace(go.Scatter(
    x=market_data["datetime"],
    y=market_data["SMA20"],
    name="SMA 20",
    line=dict(width=1.5)
))

fig.add_trace(go.Scatter(
    x=market_data["datetime"],
    y=market_data["SMA50"],
    name="SMA 50",
    line=dict(width=1.5)
))

fig.update_layout(
    template="plotly_dark",
    height=550,
    xaxis_rangeslider_visible=False,
    paper_bgcolor="#070b12",
    plot_bgcolor="#070b12",
    margin=dict(l=10, r=10, t=30, b=10)
)

st.plotly_chart(fig, use_container_width=True)

# ---------------------- STRATEGY ANALYSIS ----------------

st.markdown("## SEVEN ANALYSIS ENGINES")

analysis_results = []

def add_result(name, reading, explanation):
    analysis_results.append({
        "Analysis Engine": name,
        "Reading": reading,
        "Explanation": explanation
    })


if strategies["Moving Average"]:
    if latest["SMA20"] > latest["SMA50"]:
        reading = "Positive MA alignment"
    else:
        reading = "Negative MA alignment"

    add_result(
        "Moving Average",
        reading,
        "Compares the 20-period and 50-period averages."
    )


if strategies["RSI"]:
    rsi_value = float(latest["RSI"])

    if rsi_value >= 70:
        reading = "High RSI"
    elif rsi_value <= 30:
        reading = "Low RSI"
    else:
        reading = "Middle RSI range"

    add_result(
        "RSI",
        reading,
        f"Current RSI reading: {rsi_value:.2f}"
    )


if strategies["MACD"]:
    if latest["MACD"] > latest["MACD_SIGNAL"]:
        reading = "MACD above signal line"
    else:
        reading = "MACD below signal line"

    add_result(
        "MACD",
        reading,
        "Compares MACD with its signal line."
    )


if strategies["Bollinger Bands"]:
    if current_price > latest["BB_UPPER"]:
        reading = "Above upper band"
    elif current_price < latest["BB_LOWER"]:
        reading = "Below lower band"
    else:
        reading = "Inside Bollinger Bands"

    add_result(
        "Bollinger Bands",
        reading,
        "Measures price position relative to volatility bands."
    )


if strategies["Support & Resistance"]:
    add_result(
        "Support & Resistance",
        "Levels calculated",
        (
            f"Support: {latest['SUPPORT']:.5f} | "
            f"Resistance: {latest['RESISTANCE']:.5f}"
        )
    )


if strategies["Breakout"]:
    prior_high = market_data["high"].iloc[-21:-1].max()
    prior_low = market_data["low"].iloc[-21:-1].min()

    if current_price > prior_high:
        reading = "Above previous range"
    elif current_price < prior_low:
        reading = "Below previous range"
    else:
        reading = "Inside previous range"

    add_result(
        "Breakout",
        reading,
        "Compares current price with the previous 20-bar range."
    )


if strategies["Trend Following"]:
    if latest["SMA20"] > latest["SMA50"]:
        reading = "Upward average trend"
    else:
        reading = "Downward average trend"

    add_result(
        "Trend Following",
        reading,
        "Uses moving averages to describe the recent trend."
    )


if analysis_results:
    results_df = pd.DataFrame(analysis_results)
    st.dataframe(
        results_df,
        use_container_width=True,
        hide_index=True
    )
else:
    st.warning("Select at least one analysis engine.")

# ---------------------- RSI CHART ------------------------

st.markdown("## RSI MONITOR")

rsi_fig = go.Figure()

rsi_fig.add_trace(go.Scatter(
    x=market_data["datetime"],
    y=market_data["RSI"],
    name="RSI",
    line=dict(width=2)
))

rsi_fig.add_hline(y=70, line_dash="dash")
rsi_fig.add_hline(y=30, line_dash="dash")

rsi_fig.update_layout(
    template="plotly_dark",
    height=300,
    yaxis=dict(range=[0, 100]),
    paper_bgcolor="#070b12",
    plot_bgcolor="#070b12"
)

st.plotly_chart(rsi_fig, use_container_width=True)

# ---------------------- SUPPORT LEVELS --------------------

st.markdown("## MARKET LEVELS")

level1, level2, level3 = st.columns(3)

with level1:
    st.metric(
        "Support",
        f"{latest['SUPPORT']:.5f}"
    )

with level2:
    st.metric(
        "Resistance",
        f"{latest['RESISTANCE']:.5f}"
    )

with level3:
    st.metric(
        "RSI",
        f"{latest['RSI']:.2f}"
    )

# ---------------------- SYSTEM STATUS ---------------------

st.markdown("---")
st.markdown("## SYSTEM STATUS")

status1, status2, status3 = st.columns(3)

with status1:
    st.success("Dashboard operational")

with status2:
    st.success(f"Data: {data_status}")

with status3:
    st.info(f"Platform selected: {broker}")

st.caption(
    "TRADO AI V8 | Educational analysis software. "
    "Indicators are calculations, not guaranteed predictions. "
    "Demo prices are synthetic and may not represent real markets. "
    "Read-only API data does not connect to a broker account."
)

if st.button("REFRESH DASHBOARD"):
    st.cache_data.clear()
    st.rerun()

   
