              import streamlit as st
import pandas as pd
import numpy as np
import time
import plotly.graph_objects as go
import streamlit.components.v1 as components
        st.plotly_chart(fig, use_container_width=True, config={"displayModeBar":False})
        st.caption("Synthetic example curve, not an account statement or performance record.")

    st.markdown(" ")
    c1, c2 = st.columns([1,1], gap="large")
    with c1:
        st.markdown('<div class="panel-title">Learning activity</div>', unsafe_allow_html=True)
        examples = [
            ("EMA 20 / EMA 50", "Moving-average comparison", "Study"),
            ("RSI 14", "Momentum indicator basics", "Study"),
            ("Candlestick patterns", "How to read OHLC bars", "Study"),
            ("Risk concepts", "Volatility, spread and uncertainty", "Study"),
        ]
        for name, desc, tag in examples:
            st.markdown(
                f'<div class="activity-row"><div><div class="activity-symbol">{name}</div>'
                f'<div class="activity-meta">{desc}</div></div>'
                f'<div class="activity-tag">{tag}</div></div>',
                unsafe_allow_html=True
            )
    with c2:
        st.markdown('<div class="panel-title">Broker platform overview</div>', unsafe_allow_html=True)
        broker = st.selectbox("Choose a platform to view", ["MetaTrader 5", "Exness"])
        st.markdown(
            f'<div class="broker-chip"><div style="font-size:13px;font-weight:750;color:#edf4f8">{broker}</div>'
            '<div class="activity-meta" style="margin-top:5px">Status: Not connected · Demo learning panel</div>'
            '<div class="activity-meta">No username, password, investor password or OTP is requested.</div></div>',
            unsafe_allow_html=True
        )
        st.caption("This selector is informational only. TRADO does not connect to broker accounts or place orders.")
elif page == "Markets":
    st.subheader("Market Explorer")
    choices = ["EUR/USD", "GBP/USD", "USD/JPY", "AUD/USD", "USD/CAD", "XAU/USD"]
    symbol = st.selectbox("Instrument", choices)
    if st.button("Load / refresh data"):
        market_data.clear()
    with st.spinner("Requesting provider data..."):
        df, error = market_data(symbol, DATA_KEY)
    if df is None:
        st.info(error)
        st.caption("Market Explorer requires a configured Twelve Data key.")
    else:
        df = indicators(df)
        last = df.iloc[-1]
        x,y,z = st.columns(3)
        x.metric("Latest returned close", f"{last.close:.5f}")
        y.metric("EMA 20", f"{last.EMA20:.5f}")
        z.metric("EMA 50", f"{last.EMA50:.5f}")
        st.plotly_chart(make_chart(df, symbol), use_container_width=True)
        st.caption(f"Twelve Data • 5-minute interval • Latest returned candle: {last.datetime}")
        st.dataframe(df[["datetime","open","high","low","close","EMA20","EMA50","RSI14"]].tail(12),
                     use_container_width=True, hide_index=True)

elif page == "AI Analyst":
    st.subheader("🧠 TRADO AI Analyst")
    st.caption("Ask for educational explanations of indicators, market structure, and financial terminology.")
    if not OPENAI_KEY:
        st.error("Add OPENAI_API_KEY in Streamlit Community Cloud → App settings → Secrets.")
    else:
        question = st.text_area("Ask TRADO AI", placeholder="Explain how EMA 20 and EMA 50 differ.")
        if st.button("Ask TRADO AI", type="primary") and question.strip():
            try:
                client = OpenAI(api_key=OPENAI_KEY)
                response = client.responses.create(
                    model=OPENAI_MODEL,
                    instructions=(
                        "You are TRADO AI, an educational market-learning assistant. "
                        "Explain concepts clearly and cautiously. Do not provide personalized financial advice, "
                        "buy/sell recommendations, trade entries/exits, leverage suggestions, or profit promises. "
                        "Do not claim to have live market data unless data is explicitly supplied. "
                        "Explain uncertainty and limitations. This app is demo-only and cannot execute trades."
                    ),
                    input=question.strip(),
                    max_output_tokens=700,
                )
                st.session_state["last_ai_answer"] = response.output_text
                st.session_state["last_ai_question"] = question.strip()
            except Exception as e:
                st.error(f"AI request failed ({type(e).__name__}). Check your API key, model access and API billing.")
        if st.session_state.get("last_ai_answer"):
            st.markdown("### TRADO AI response")
            st.markdown(st.session_state["last_ai_answer"])
            with st.expander("Your question"):
                st.write(st.session_state.get("last_ai_question", ""))

elif page == "Learn":
    st.subheader("Market learning library")
    with st.expander("Candlesticks"):
        st.write("A candlestick shows open, high, low and close prices for a time interval. It describes past data, not the future.")
    with st.expander("Exponential moving average (EMA)"):
        st.write("An EMA weights recent observations more heavily. It can help describe a trend, but it lags price and can mislead in sideways markets.")
    with st.expander("Relative Strength Index (RSI)"):
        st.write("RSI is a momentum oscillator often displayed from 0 to 100. Common thresholds are not automatic instructions to buy or sell.")
    with st.expander("Risk and uncertainty"):
        st.write("Prices can move unpredictably. Leverage, volatility, spreads, fees and gaps can magnify losses. This project is restricted to education and data viewing.")

elif page == "Settings":
    st.subheader("Configuration & security")
    st.write("Add keys in Streamlit Community Cloud → your app → Settings → Secrets.")
    st.code('OPENAI_API_KEY = "your-private-key"\nOPENAI_MODEL = "gpt-5.5"\nTWELVE_DATA_API_KEY = "optional-private-data-key"\nSMTP_HOST = "smtp.example.com"\nSMTP_PORT = "587"\nSMTP_USERNAME = "your-mailbox"\nSMTP_PASSWORD = "your-mail-app-password"\nSMTP_FROM = "your-mailbox@example.com"', language="toml")
    st.write(f"OpenAI key: {'Configured' if OPENAI_KEY else 'Missing'}")
    st.write(f"Market data key: {'Configured' if DATA_KEY else 'Missing (optional)'}")
    st.write(f"Model: {OPENAI_MODEL}")
    st.error("Never commit API keys or SMTP credentials to GitHub. TRADO does not collect broker passwords or connect to live accounts.")

st.divider()
st.caption("TRADO AI v7.0 • Educational demo • No broker login • No trade execution")
