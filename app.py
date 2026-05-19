import streamlit as st
import yfinance as yf
import pandas as pd
import plotly.graph_objects as go
import numpy as np

from sklearn.linear_model import LinearRegression

from ta.momentum import RSIIndicator
from ta.trend import MACD, EMAIndicator
from ta.volatility import BollingerBands

from streamlit_autorefresh import st_autorefresh
from yahooquery import search

# =========================
# PAGE CONFIG
# =========================

st.set_page_config(
    page_title="AI Trading Platform Pro",
    page_icon="📈",
    layout="wide"
)

# =========================
# AUTO REFRESH
# =========================

st_autorefresh(
    interval=10000,
    key="live_market"
)

# =========================
# CUSTOM CSS
# =========================

st.markdown("""
<style>

.main {
    background-color: #0E1117;
    color: white;
}

.hero {
    background: linear-gradient(90deg, #0f172a, #1e293b);
    padding: 40px;
    border-radius: 20px;
    text-align: center;
    margin-bottom: 30px;
}

.hero h1 {
    color: white;
    font-size: 50px;
}

.hero p {
    color: #cbd5e1;
    font-size: 20px;
}

.stMetric {
    background-color: #1e293b;
    padding: 15px;
    border-radius: 15px;
}

[data-testid="stMetricLabel"] {
    color: white !important;
    font-size: 18px;
}

[data-testid="stMetricValue"] {
    color: white !important;
    font-size: 35px;
    font-weight: bold;
}

</style>
""", unsafe_allow_html=True)

# =========================
# HERO SECTION
# =========================

st.markdown("""
<div class="hero">
    <h1>🚀 AI Trading Platform Pro</h1>
    <p>Live AI Powered Stock Market Analysis Platform</p>
</div>
""", unsafe_allow_html=True)

# =========================
# MARKET STATUS
# =========================

st.subheader("🌍 Live Market Status")

c1, c2, c3 = st.columns(3)

c1.success("🇮🇳 NSE Market : LIVE")
c2.info("🇺🇸 US Market : LIVE")
c3.warning("₿ Crypto Market : 24/7")

# =========================
# SIDEBAR
# =========================

st.sidebar.title("📌 Navigation")

page = st.sidebar.radio(
    "Go To",
    [
        "Home",
        "Live Market",
        "Live AI Prediction",
        "Portfolio",
        "Nifty Tracker"
    ]
)

# =========================
# HOME PAGE
# =========================

if page == "Home":

    st.header("📈 Welcome to AI Trading Platform")

    st.write("""
    Features:
    - Live Market Updates
    - AI Prediction
    - RSI Indicator
    - MACD Indicator
    - EMA Crossover
    - Bollinger Bands
    - AI Buy/Sell Score
    - Portfolio Tracking
    """)

    # Market Movers

    st.subheader("🔥 Market Movers")

    g1, g2 = st.columns(2)

    with g1:

        st.success("📈 Top Gainers")

        st.write("""
        - RELIANCE.NS
        - TCS.NS
        - TSLA
        - NVDA
        """)

    with g2:

        st.error("📉 Top Losers")

        st.write("""
        - BTC-USD
        - ETH-USD
        - WIPRO.NS
        - SBIN.NS
        """)

    # News

    st.subheader("📰 Market News")

    st.info("""
    📌 NVIDIA rises after AI demand

    📌 Bitcoin volatility increases

    📌 Reliance expands digital business

    📌 Indian IT sector growth continues
    """)

# =========================
# LIVE MARKET
# =========================

elif page == "Live Market":

    st.header("📊 Live Stock Market")

    # AUTO SEARCH

    user_input = st.text_input(
        "🔍 Search Any Company",
        "Reliance"
    )

    stock_symbol = ""

    try:

        result = search(user_input)

        stock_symbol = result["quotes"][0]["symbol"]

        st.success(f"✅ Found Stock: {stock_symbol}")

    except:

        st.error("❌ Company not found")

    stock = stock_symbol

    # PERIOD

    period = st.selectbox(
        "Select Time Period",
        ["1mo", "3mo", "6mo", "1y", "5y"]
    )

    # DOWNLOAD DATA

    data = yf.download(stock, period=period)

    # FIX YFINANCE ISSUE

    if isinstance(data.columns, pd.MultiIndex):
        data.columns = data.columns.get_level_values(0)

    # CHECK DATA

    if not data.empty:

        # =========================
        # INDICATORS
        # =========================

        # RSI

        rsi_indicator = RSIIndicator(close=data["Close"])

        data["RSI"] = rsi_indicator.rsi()

        # MA20

        data["MA20"] = data["Close"].rolling(window=20).mean()

        # MACD

        macd = MACD(close=data["Close"])

        data["MACD"] = macd.macd()

        data["MACD_SIGNAL"] = macd.macd_signal()

        # EMA

        ema20 = EMAIndicator(close=data["Close"], window=20)

        ema50 = EMAIndicator(close=data["Close"], window=50)

        data["EMA20"] = ema20.ema_indicator()

        data["EMA50"] = ema50.ema_indicator()

        # Bollinger Bands

        bb = BollingerBands(
            close=data["Close"],
            window=20,
            window_dev=2
        )

        data["BB_HIGH"] = bb.bollinger_hband()

        data["BB_LOW"] = bb.bollinger_lband()

        # =========================
        # BASIC METRICS
        # =========================

        latest_close = float(data["Close"].iloc[-1])

        highest = float(data["High"].max())

        lowest = float(data["Low"].min())

        latest_rsi = float(data["RSI"].dropna().iloc[-1])

        st.subheader("📌 Market Overview")

        m1, m2, m3, m4 = st.columns(4)

        m1.metric(
            "Current Price",
            f"₹{latest_close:.2f}"
        )

        m2.metric(
            "Highest",
            f"₹{highest:.2f}"
        )

        m3.metric(
            "Lowest",
            f"₹{lowest:.2f}"
        )

        m4.metric(
            "RSI",
            f"{latest_rsi:.2f}"
        )

        # =========================
        # RSI SIGNAL
        # =========================

        st.subheader("🤖 AI Trading Signal")

        if latest_rsi < 30:

            st.success("🟢 BUY SIGNAL → Oversold")

        elif latest_rsi > 70:

            st.error("🔴 SELL SIGNAL → Overbought")

        else:

            st.warning("🟡 HOLD → Neutral")

        # =========================
        # ADVANCED AI ANALYSIS
        # =========================

        st.subheader("🚀 Advanced AI Analysis")

        # MACD SIGNAL

        if data["MACD"].iloc[-1] > data["MACD_SIGNAL"].iloc[-1]:

            st.success("📈 MACD Signal: Bullish")

        else:

            st.error("📉 MACD Signal: Bearish")

        # EMA SIGNAL

        if data["EMA20"].iloc[-1] > data["EMA50"].iloc[-1]:

            st.success("🟢 EMA Crossover: Uptrend")

        else:

            st.error("🔴 EMA Crossover: Downtrend")

        # BOLLINGER SIGNAL

        upper_band = float(data["BB_HIGH"].iloc[-1])

        lower_band = float(data["BB_LOW"].iloc[-1])

        if latest_close > upper_band:

            st.warning("⚠ Price Near Upper Bollinger Band")

        elif latest_close < lower_band:

            st.warning("⚠ Price Near Lower Bollinger Band")

        # VOLUME

        avg_volume = data["Volume"].mean()

        latest_volume = data["Volume"].iloc[-1]

        if latest_volume > avg_volume:

            st.info("📊 High Trading Volume")

        else:

            st.info("📉 Low Trading Volume")

        # =========================
        # AI SCORE
        # =========================

        st.subheader("🎯 AI Buy/Sell Score")

        score = 0

        # RSI SCORE

        if latest_rsi < 30:
            score += 25

        elif latest_rsi > 70:
            score -= 25

        # MACD SCORE

        if data["MACD"].iloc[-1] > data["MACD_SIGNAL"].iloc[-1]:
            score += 25

        else:
            score -= 25

        # EMA SCORE

        if data["EMA20"].iloc[-1] > data["EMA50"].iloc[-1]:
            score += 25

        else:
            score -= 25

        # VOLUME SCORE

        if latest_volume > avg_volume:
            score += 25

        # FINAL SCORE

        final_score = score + 50

        final_score = max(0, min(100, final_score))

        st.metric(
            "AI Trading Score",
            f"{final_score}/100"
        )

        # FINAL RECOMMENDATION

        if final_score >= 75:

            st.success("🚀 Strong BUY Signal")

        elif final_score >= 55:

            st.info("📈 Moderate BUY Signal")

        elif final_score >= 40:

            st.warning("🟡 HOLD")

        else:

            st.error("🔴 SELL Signal")

        # =========================
        # CANDLESTICK CHART
        # =========================

        st.subheader("🕯 Live Candlestick Chart")

        fig = go.Figure(data=[go.Candlestick(
            x=data.index,
            open=data["Open"],
            high=data["High"],
            low=data["Low"],
            close=data["Close"]
        )])

        fig.update_layout(
            template="plotly_dark",
            xaxis_rangeslider_visible=False,
            height=650
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

        # =========================
        # MACD CHART
        # =========================

        st.subheader("📈 MACD Indicator")

        macd_chart = pd.DataFrame({
            "MACD": data["MACD"],
            "Signal": data["MACD_SIGNAL"]
        })

        st.line_chart(macd_chart)

        # =========================
        # EMA CHART
        # =========================

        st.subheader("📉 EMA Crossover")

        ema_chart = pd.DataFrame({
            "EMA20": data["EMA20"],
            "EMA50": data["EMA50"]
        })

        st.line_chart(ema_chart)

        # =========================
        # BOLLINGER CHART
        # =========================

        st.subheader("📊 Bollinger Bands")

        bb_chart = pd.DataFrame({
            "Close": data["Close"],
            "Upper Band": data["BB_HIGH"],
            "Lower Band": data["BB_LOW"]
        })

        st.line_chart(bb_chart)

        # =========================
        # DOWNLOAD
        # =========================

        with st.expander("📄 Show Full Market Data"):

            st.dataframe(data)

            csv = data.to_csv().encode("utf-8")

            st.download_button(
                label="📥 Download Market Data",
                data=csv,
                file_name="stock_data.csv",
                mime="text/csv"
            )

# =========================
# LIVE AI PREDICTION
# =========================

elif page == "Live AI Prediction":

    st.header("🤖 Live AI Prediction")

    user_input = st.text_input(
        "🔍 Search Any Company",
        "Tesla"
    )

    stock_symbol = ""

    try:

        result = search(user_input)

        stock_symbol = result["quotes"][0]["symbol"]

        st.success(f"✅ Found Stock: {stock_symbol}")

    except:

        st.error("❌ Company not found")

    stock = stock_symbol

    # PERIOD

    period = st.selectbox(
        "Select Period",
        ["3mo", "6mo", "1y"]
    )

    # DOWNLOAD

    data = yf.download(stock, period=period)

    if isinstance(data.columns, pd.MultiIndex):
        data.columns = data.columns.get_level_values(0)

    if not data.empty:

        data = data.dropna()

        # AI MODEL

        data["Days"] = np.arange(len(data))

        X = data[["Days"]]

        y = data["Close"]

        model = LinearRegression()

        model.fit(X, y)

        # LIVE PREDICTION

        future_day = [[len(data) + 1]]

        prediction = float(
            model.predict(future_day)[0]
        )

        current_price = float(
            data["Close"].iloc[-1]
        )

        # RESULTS

        st.subheader("📊 Live AI Prediction")

        p1, p2 = st.columns(2)

        p1.metric(
            "Current Price",
            f"₹{current_price:.2f}"
        )

        p2.metric(
            "Next Prediction",
            f"₹{prediction:.2f}"
        )

        if prediction > current_price:

            st.success(
                "🟢 Bullish Trend Expected"
            )

        else:

            st.error(
                "🔴 Bearish Trend Expected"
            )

        # CHART

        st.subheader("📈 Prediction Chart")

        st.line_chart(data["Close"])

# =========================
# PORTFOLIO
# =========================

elif page == "Portfolio":

    st.header("💼 Portfolio Calculator")

    stock_price = st.number_input(
        "Enter Stock Price",
        min_value=1.0,
        value=1000.0
    )

    quantity = st.number_input(
        "Enter Quantity",
        min_value=1,
        value=10
    )

    investment = stock_price * quantity

    expected = investment * 1.15

    st.info(
        f"📌 Total Investment: ₹{investment:,.2f}"
    )

    st.success(
        f"🚀 Estimated Future Value: ₹{expected:,.2f}"
    )

# =========================
# NIFTY TRACKER
# =========================

elif page == "Nifty Tracker":

    st.header("🇮🇳 Nifty 50 Tracker")

    nifty_stocks = [
        "RELIANCE.NS",
        "TCS.NS",
        "INFY.NS",
        "SBIN.NS",
        "HDFCBANK.NS"
    ]

    tracker = {}

    for s in nifty_stocks:

        try:

            d = yf.download(s, period="5d")

            if isinstance(
                d.columns,
                pd.MultiIndex
            ):
                d.columns = d.columns.get_level_values(0)

            price = float(
                d["Close"].iloc[-1]
            )

            tracker[s] = f"₹{price:.2f}"

        except:

            tracker[s] = "Error"

    tracker_df = pd.DataFrame(
        tracker.items(),
        columns=["Stock", "Price"]
    )

    st.dataframe(tracker_df)

# =========================
# FOOTER
# =========================

st.markdown("---")

st.caption(
    "© 2026 AI Trading Platform Pro | Built with Python & Streamlit"
)