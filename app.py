
import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import urllib.parse
import urllib.request
import json
import os
from datetime import datetime, timezone

# ==========================================================
# TRADO AI V8 — MULTI-BROKER SIGNAL TERMINAL
# Signals only | No automatic trade execution
# ==========================================================

st.set_page_config(
    page_title="TRADO AI V8",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------- SESSION STATE ----------------

if "refresh" not in st.session_state:
    st.session_state.refresh = 0

# ---------------- CINEMATIC DESIGN ----------------

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;500;600;700;800&family=Rajdhani:wght@400;500;600;700&display=swap');

.stApp {
    background: radial-gradient(circle at top, #102d38, #071017 50%, #03070b);
    color: #e9ffff;
    font-family: 'Rajdhani', sans-serif;
}

h1, h2, h3 {
    font-family: 'Orbitron', sans-serif !important;
}

section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #091923, #03090e);
    border-right: 1px solid #174b58;
}

.block-container {
    padding-top: 1.5rem;
}

.hero {
    text-align: center;
    padding: 30px 15px;
    border: 1px solid #176071;
    border-radius: 18px;
    background: linear-gradient(130deg, #0c2731, #071117, #102b34);
    box-shadow: 0 0 30px #00e5ff20;
}

.hero-title {
    font-family: 'Orbitron', sans-serif;
    font-size: clamp(30px, 5vw, 55px);
    font-weight: 800;
    letter-spacing: 8px;
    color: #eaffff;
    text-shadow: 0 0 15px #00e5ff, 0 0 35px #00e5ff66;
}

.hero-subtitle {
    color: #66dce8;
    letter-spacing: 4px;
    font-size: 13px;
}

.reactor {
    width: 85px;
    height: 85px;
    margin: 10px auto 20px;
    border: 3px solid #00e5ff;
    border-radius: 50%;
    box-shadow: 0 0 15px #00e5ff, inset 0 0 18px #00e5ff;
    position: relative;
    animation: spin 6s linear infinite, glow 2s ease-in-out infinite;
}

.reactor:before {
    content: "";
    position: absolute;
    inset: 12px;
    border: 3px dashed #80ffff;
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

@keyframes spin {
    from { transform: rotate(0deg); }
    to { transform: rotate(360deg); }
}

@keyframes glow {
    0%, 100% { filter: brightness(1); }
    50% { filter: brightness(1.8); }
}

.metric {
    padding: 17px;
    border: 1px solid #19515d;
    border-radius: 12px;
    background: linear-gradient(145deg, #102731, #08151c);
    box-shadow: 0 0 15px #00e5ff10;
}

.metric-label {
    color: #80b9c3;
    font-size: 12px;
    letter-spacing: 2px;
}

.metric-value {
    color: #eaffff;
    font-family: 'Orbitron', sans-serif;
    font-size: 23px;
    margin-top: 8px;
}

.status {
    color: #00e5a0;
    font-family: 'Orbitron', sans-serif;
    letter-spacing: 2px;
    font-size: 12px;
}

div.stButton > button {
    background: linear-gradient(90deg, #006b80, #00c8d9);
    color: white;
    border: none;
    border-radius: 9px;
    font-family: 'Orbitron', sans-serif;
    font-weight: 600;
}

div.stButton > button:hover {
    box-shadow: 0 0 20px #00e5ff;
}

footer {
    visibility: hidden;
}
</style>
""", unsafe_allow_html=True)

# ---------------- HEADER ----------------

st.markdown("""
<div class="hero">
    <div class="reactor"></div>
    <div class="hero-title">TRADO AI</div>
    <div class="hero-subtitle">V8 MULTI-BROKER SIGNAL TERMINAL</div>
    <br>
    <div class="status">● ANALYSIS SYSTEM ONLINE</div>
</div>
""", unsafe_allow_html=True)

st.write("")

# ---------------- SIDEBAR ----------------

with st.sidebar:
    st.markdown("## ⚡ TRADO CONTROL")

    account_mode = st.selectbox(
        "ANALYSIS MODE",
        ["Demo analysis", "Live market analysis"]
    )

    broker = st.selectbox(
        "BROKER / PLATFORM",
        [
            "Exness",
            "MetaTrader 5",
            "Binance",
            "Deriv",
            "IC Markets",
            "Other broker"
        ]
    )

    market = st.selectbox(
        "SELECT MARKET",
        [
            "EUR/USD",
            "GBP/USD",
            "USD/JPY",
            "XAU/USD",
            "WTI/USD",
            "BTC/USD",
            "ETH/USD"
        ]
    )

    timeframe = st.selectbox(
        "TIMEFRAME",
        ["1min", "5min", "15min", "30min", "1h", "4h"]
    )

    data_source = st.selectbox(
        "MARKET DATA SOURCE",
        url = (
    "https://api.twelvedata.com/time_series?"
    + urllib.parse.urlencode(params)

    )

    st.markdown("---")
    st.markdown("### STRATEGY ENGINE")

    selected_strategies = []

    strategy_names = [
        "Moving Average crossover",
        "RSI",
        "MACD",
        "Bollinger Bands",
        "Support and resistance",
        "Breakout",
        "Trend following"
    ]

    for strategy in strategy_names:
        if st.checkbox(strategy, value=True, key=strategy):
            selected_strategies.append(strategy)

    st.markdown("---")

    if st.button("⟳ REFRESH ANALYSIS", use_container_width=True):
        st.session_state.refresh += 1
        st.rerun()

    st.markdown("---")
    st.caption("TRADO AI V8")
    st.caption("Signals only — no trade execution.")
    st.caption("Broker passwords are never requested.")

# ---------------- MARKET SYMBOLS ----------------

SYMBOLS = {
    "EUR/USD": "EUR/USD",
    "GBP/USD": "GBP/USD",
    "USD/JPY": "USD/JPY",
    "XAU/USD": "XAU/USD",
    "WTI/USD": "WTI/USD",
    "BTC/USD": "BTC/USD",
    "ETH/USD": "ETH/USD"
}

BASE_PRICES = {
    "EUR/USD": 1.08,
    "GBP/USD": 1.27,
    "USD/JPY": 150.0,
    "XAU/USD": 2650.0,
    "WTI/USD": 70.0,
    "BTC/USD": 95000.0,
    "ETH/USD": 3500.0
}

# ---------------- DEMO DATA ----------------

def create_demo_data(symbol, interval, count, refresh):
    seed = (
        sum(ord(c) for c in symbol)
        + sum(ord(c) for c in interval)
        + refresh
    )

    rng = np.random.default_rng(seed)
    base = BASE_PRICES[symbol]

    volatility = base * 0.001
    changes = rng.normal(0, volatility, count)

    close = base + np.cumsum(changes)
    open_price = np.concatenate(([base], close[:-1]))

    high = np.maximum(open_price, close) + rng.uniform(
        0, volatility, count
    )

    low = np.minimum(open_price, close) - rng.uniform(
        0, volatility, count
    )

    minutes = {
        "1min": 1,
        "5min": 5,
        "15min": 15,
        "30min": 30,
        "1h": 60,
        "4h": 240
    }[interval]

    dates = pd.date_range(
        end=pd.Timestamp.now(tz="UTC"),
        periods=count,
        freq=f"{minutes}min"
    )

    return pd.DataFrame({
        "time": dates,
        "open": open_price,
        "high": high,
        "low": low,
        "close": close,
        "volume": rng.integers(100, 2000, count)
    })

# ---------------- TWELVE DATA LIVE FEED ----------------

def get_api_key():
    try:
        key = st.secrets.get("TWELVE_DATA_API_KEY", "")
        if key:
            return key
    except Exception:
        pass

    return os.getenv("TWELVE_DATA_API_KEY", "")


def get_live_data(symbol, interval, count=100):
    api_key = get_api_key()

    if not api_key:
        raise ValueError(
            "Twelve Data API key is missing. "
            "Add TWELVE_DATA_API_KEY to Streamlit secrets."
        )

    params = {
        "symbol": SYMBOLS[symbol],
        "interval": interval,
        "outputsize": count,
        "apikey": api_key,
        "timezone": "UTC"
    }

    url = (
        "https://api.twelvedata.com/time_series?"
        + urllib.parse.urlencode(params)
    )

    request = urllib.request.Request(
        url,
        headers={"User-Agent": "TRADO-AI/8.0"}
    )

    with urllib.request.urlopen(request, timeout=20) as response:
        result = json.loads(response.read().decode("utf-8"))

    if "values" not in result:
        message = result.get(
            "message",
            result.get("code", "Unknown API error")
        )
        raise ValueError(str(message))

    df = pd.DataFrame(result["values"])

    df = df.rename(columns={
        "datetime": "time",
        "open": "open",
        "high": "high",
        "low": "low",
        "close": "close",
        "volume": "volume"
    })

    for column in ["open", "high", "low", "close"]:
        df[column] = pd.to_numeric(df[column], errors="coerce")

    if "volume" not in df.columns:
        df["volume"] = 0

    df["volume"] = pd.to_numeric(
        df["volume"], errors="coerce"
    ).fillna(0)

    df["time"] = pd.to_datetime(
        df["time"], utc=True, errors="coerce"
    )

    df = df.dropna(
        subset=["time", "open", "high", "low", "close"]
    )

    df = df.sort_values("time").reset_index(drop=True)

    if len(df) < 30:
        raise ValueError("Not enough price data returned.")

    return df

# ---------------- INDICATORS ----------------

def calculate_indicators(df):
    df = df.copy()

    close = df["close"]

    df["MA9"] = close.rolling(9).mean()
    df["MA21"] = close.rolling(21).mean()
    df["MA50"] = close.rolling(50).mean()

    # RSI
    delta = close.diff()

    gain = delta.clip(lower=0)
    loss = -delta.clip(upper=0)

    avg_gain = gain.ewm(
        alpha=1/14,
        min_periods=14,
        adjust=False
    ).mean()

    avg_loss = loss.ewm(
        alpha=1/14,
        min_periods=14,
        adjust=False
    ).mean()

    rs = avg_gain / avg_loss.replace(0, np.nan)

    df["RSI"] = (
        100 - (100 / (1 + rs))
    ).fillna(50)

    # MACD
    ema12 = close.ewm(span=12, adjust=False).mean()
    ema26 = close.ewm(span=26, adjust=False).mean()

    df["MACD"] = ema12 - ema26
    df["MACD_SIGNAL"] = df["MACD"].ewm(
        span=9, adjust=False
    ).mean()

    # Bollinger Bands
    middle = close.rolling(20).mean()
    deviation = close.rolling(20).std()

    df["BB_UPPER"] = middle + (2 * deviation)
    df["BB_LOWER"] = middle - (2 * deviation)

    # Support and resistance
    df["SUPPORT"] = df["low"].rolling(20).min()
    df["RESISTANCE"] = df["high"].rolling(20).max()

    # Breakout reference: previous 20 completed bars
    df["PREV_HIGH"] = df["high"].shift(1).rolling(20).max()
    df["PREV_LOW"] = df["low"].shift(1).rolling(20).min()

    return df

# ---------------- STRATEGY ENGINE ----------------

def evaluate_strategies(df, active_strategies):
    latest = df.iloc[-1]
    previous = df.iloc[-2]

    results = []

    def add(name, direction, reason):
        results.append({
            "Strategy": name,
            "Condition": direction,
            "Explanation": reason
        })

    if "Moving Average crossover" in active_strategies:
        if latest["MA9"] > latest["MA21"]:
            add(
                "Moving Average crossover",
                "Bullish",
                "MA 9 is above MA 21."
            )
        elif latest["MA9"] < latest["MA21"]:
            add(
                "Moving Average crossover",
                "Bearish",
                "MA 9 is below MA 21."
            )
        else:
            add(
                "Moving Average crossover",
                "Neutral",
                "Moving averages are close together."
            )

    if "RSI" in active_strategies:
        rsi = latest["RSI"]

        if rsi < 30:
            add("RSI", "Bullish", "RSI is below 30.")
        elif rsi > 70:
            add("RSI", "Bearish", "RSI is above 70.")
        else:
            add("RSI", "Neutral", "RSI is between 30 and 70.")

    if "MACD" in active_strategies:
        if latest["MACD"] > latest["MACD_SIGNAL"]:
            add("MACD", "Bullish", "MACD is above its signal line.")
        elif latest["MACD"] < latest["MACD_SIGNAL"]:
            add("MACD", "Bearish", "MACD is below its signal line.")
        else:
            add("MACD", "Neutral", "MACD lines are aligned.")

    if "Bollinger Bands" in active_strategies:
        if latest["close"] < latest["BB_LOWER"]:
            add(
                "Bollinger Bands",
                "Bullish",
                "Price is below the lower band."
            )
        elif latest["close"] > latest["BB_UPPER"]:
            add(
                "Bollinger Bands",
                "Bearish",
                "Price is above the upper band."
            )
        else:
            add(
                "Bollinger Bands",
                "Neutral",
                "Price is inside the bands."
            )

    if "Support and resistance" in active_strategies:
        support = latest["SUPPORT"]
        resistance = latest["RESISTANCE"]
        price = latest["close"]

        distance_support = abs(price - support) / max(abs(price), 1e-10)
        distance_resistance = abs(resistance - price) / max(abs(price), 1e-10)

        if distance_support < 0.002:
            add(
                "Support and resistance",
                "Bullish",
                "Price is near the calculated support area."
            )
        elif distance_resistance < 0.002:
            add(
                "Support and resistance",
                "Bearish",
                "Price is near the calculated resistance area."
            )
        else:
            add(
                "Support and resistance",
                "Neutral",
                "Price is between the calculated levels."
            )

    if "Breakout" in active_strategies:
        if latest["close"] > latest["PREV_HIGH"]:
            add(
                "Breakout",
                "Bullish",
                "Price is above the previous 20-bar high."
            )
        elif latest["close"] < latest["PREV_LOW"]:
            add(
                "Breakout",
                "Bearish",
                "Price is below the previous 20-bar low."
            )
        else:
            add(
                "Breakout",
                "Neutral",
                "No 20-bar breakout detected."
            )

    if "Trend following" in active_strategies:
        if (
            latest["close"] > latest["MA21"]
            and latest["MA21"] > latest["MA50"]
        ):
            add(
                "Trend following",
                "Bullish",
                "Price and moving averages show upward alignment."
            )
        elif (
            latest["close"] < latest["MA21"]
            and latest["MA21"] < latest["MA50"]
        ):
            add(
                "Trend following",
                "Bearish",
                "Price and moving averages show downward alignment."
            )
        else:
            add(
                "Trend following",
                "Neutral",
                "Trend alignment is mixed."
            )

    return results

# ---------------- LOAD MARKET DATA ----------------

st.markdown("## MARKET INTELLIGENCE")

if not selected_strategies:
    st.warning("Select at least one strategy in the sidebar.")
    st.stop()

try:
    if data_source == "Twelve Data live feed":
        df = get_live_data(market, timeframe)
        data_status = "LIVE DATA"
    else:
        df = create_demo_data(
            market,
            timeframe,
            150,
            st.session_state.refresh
        )
        data_status = "SIMULATED DATA"

except Exception as error:
    st.error(f"Market data unavailable: {error}")
    st.info(
        "Choose Demo simulation or configure your Twelve Data API key."
    )
    st.stop()

df = calculate_indicators(df)

latest = df.iloc[-1]
previous = df.iloc[-2]

price = latest["close"]
change = price - previous["close"]
percentage = (change / previous["close"]) * 100

# ---------------- STRATEGY RESULTS ----------------

results = evaluate_strategies(df, selected_strategies)

bullish = sum(
    1 for item in results if item["Condition"] == "Bullish"
)

bearish = sum(
    1 for item in results if item["Condition"] == "Bearish"
)

neutral = sum(
    1 for item in results if item["Condition"] == "Neutral"
)

total = len(results)

if bullish > bearish:
    overall = "BULLISH CONDITIONS"
elif bearish > bullish:
    overall = "BEARISH CONDITIONS"
else:
    overall = "MIXED / NEUTRAL"

agreement = max(bullish, bearish, neutral) / total * 100

# ---------------- METRIC CARDS ----------------

def show_metric(column, label, value):
    with column:
        st.markdown(
            f"""
            <div class="metric">
                <div class="metric-label">{label}</div>
                <div class="metric-value">{value}</div>
            </div>
            """,
            unsafe_allow_html=True
        )

c1, c2, c3, c4 = st.columns(4)

show_metric(c1, "MARKET PRICE", f"{price:,.5f}")
show_metric(c2, "PRICE CHANGE", f"{change:+.5f}")
show_metric(c3, "CHANGE %", f"{percentage:+.3f}%")
show_metric(c4, "RSI", f"{latest['RSI']:.1f}")

st.write("")

# ---------------- OVERALL ANALYSIS ----------------

st.markdown("### TRADO STRATEGY CONSENSUS")

if overall == "BULLISH CONDITIONS":
    st.success(overall)
elif overall == "BEARISH CONDITIONS":
    st.warning(overall)
else:
    st.info(overall)

st.progress(int(agreement))

a, b, c = st.columns(3)

a.metric("Bullish conditions", bullish)
b.metric("Bearish conditions", bearish)
c.metric("Neutral conditions", neutral)

st.caption(
    "Consensus measures agreement between selected indicators. "
    "It is not a probability of profit or a trade instruction."
)

# ---------------- CHARTS ----------------

chart_tab, strategy_tab, account_tab, system_tab = st.tabs([
    "📊 MARKET CHART",
    "🧠 STRATEGY ANALYSIS",
    "🔐 ACCOUNT CENTER",
    "⚙️ SYSTEM"
])

with chart_tab:
    st.markdown("### PRICE ACTION")

    fig = go.Figure()

    fig.add_trace(go.Candlestick(
        x=df["time"],
        open=df["open"],
        high=df["high"],
        low=df["low"],
        close=df["close"],
        name="Price",
        increasing_line_color="#00e5a0",
        decreasing_line_color="#ff496c"
    ))

    fig.add_trace(go.Scatter(
        x=df["time"],
        y=df["MA9"],
        name="MA 9",
        line=dict(color="#00e5ff", width=1.5)
    ))

    fig.add_trace(go.Scatter(
        x=df["time"],
        y=df["MA21"],
        name="MA 21",
        line=dict(color="#ffbf47", width=1.5)
    ))

    fig.update_layout(
        template="plotly_dark",
        height=520,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="#061119",
        xaxis_rangeslider_visible=False,
        margin=dict(l=10, r=10, t=25, b=10)
    )

    st.plotly_chart(fig, use_container_width=True)

    st.markdown("### RSI INDICATOR")

    rsi_fig = go.Figure()

    rsi_fig.add_trace(go.Scatter(
        x=df["time"],
        y=df["RSI"],
        name="RSI",
        line=dict(color="#00e5ff", width=2)
    ))

    rsi_fig.add_hline(
        y=70,
        line_dash="dash",
        line_color="#ff496c"
    )

    rsi_fig.add_hline(
        y=30,
        line_dash="dash",
        line_color="#00e5a0"
    )

    rsi_fig.update_layout(
        template="plotly_dark",
        height=300,
        yaxis=dict(range=[0, 100]),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="#061119"
    )

    st.plotly_chart(rsi_fig, use_container_width=True)

with strategy_tab:
    st.markdown("### INDIVIDUAL STRATEGY RESULTS")

    result_df = pd.DataFrame(results)

    st.dataframe(
        result_df,
        use_container_width=True,
        hide_index=True
    )

    st.markdown("### KEY INDICATOR VALUES")

    x, y = st.columns(2)

    x.metric("MACD", f"{latest['MACD']:.5f}")
    y.metric("MACD SIGNAL", f"{latest['MACD_SIGNAL']:.5f}")

    x.metric("MA 9", f"{latest['MA9']:.5f}")
    y.metric("MA 21", f"{latest['MA21']:.5f}")

    x.metric("SUPPORT", f"{latest['SUPPORT']:.5f}")
    y.metric("RESISTANCE", f"{latest['RESISTANCE']:.5f}")

    st.caption(
        "Indicators use historical price data and can produce false signals."
    )

with account_tab:
    st.markdown("### MULTI-BROKER ACCOUNT CENTER")

    st.info(
        "This is a view-only account setup screen. "
        "It does not connect to broker accounts or place orders."
    )

    st.write("Selected platform:", broker)
    st.write("Analysis mode:", account_mode)

    st.markdown("---")
    st.markdown("### CONNECTION STATUS")

    broker_list = [
        "Exness",
        "MetaTrader 5",
        "Binance",
        "Deriv",
        "IC Markets"
    ]

    for name in broker_list:
        st.write(f"**{name}** — Not connected")

    st.markdown("---")

    st.markdown("### SECURITY")

    st.success("Broker passwords are not collected.")
    st.success("No trade execution permissions are requested.")
    st.success("No automatic orders are sent.")

    st.caption(
        "Official read-only broker integrations would need to be "
        "implemented separately for each supported provider."
    )

with system_tab:
    st.markdown("### SYSTEM INFORMATION")

    st.write("Application: TRADO AI V8")
    st.write("Interface: Cinematic dashboard")
    st.write("Selected broker: " + broker)
    st.write("Market: " + market)
    st.write("Timeframe: " + timeframe)
    st.write("Data status: " + data_status)
    st.write("Strategies active: " + str(len(selected_strategies)))
    st.write("Execution engine: Disabled")
    st.write("Account permissions: View-only design")

    st.markdown("---")
    st.markdown("### DATA INFORMATION")

    st.write("Last candle:", str(latest["time"]))
    st.write("Number of candles:", len(df))
    st.write(
        "Application time:",
        datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    )

# ---------------- FOOTER ----------------

st.markdown("""
<br>
<div style="
text-align:center;
padding:25px;
border-top:1px solid #174b58;
color:#69aab5;
font-family:Orbitron;
letter-spacing:3px;">
TRADO AI V8
<br><br>
<span style="font-size:10px;letter-spacing:1px;">
MULTI-BROKER SIGNAL INTELLIGENCE
<br>
EDUCATIONAL ANALYSIS • NO AUTOMATIC EXECUTION
</span>
</div>
""", unsafe_allow_html=True)

