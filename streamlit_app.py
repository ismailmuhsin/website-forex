import streamlit as st
 import yfinance as yf
 import plotly.graph_objects as go
 from ta import add_all_ta_features
 st.title("📊 Analisa Forex")
 pair = st.selectbox("Pilih Pair", ["EURUSD=X", "GBPUSD=X", "XAUUSD=X"])
 df = yf.download(pair, start="2025-01-01")
 df = add_all_ta_features(df, open="Open", high="High", low="Low", close="Close", volume="Volume")
 st.subheader("Grafik Candlestick")
 fig = go.Figure(data=[go.Candlestick(x=df.index, open=df['Open'], high=df['High'], low=df['Low'], close=df['Close'])])
 st.plotly_chart(fig)
 rsi = df['momentum_rsi'].iloc[-1]
 st.subheader("🤖 Sinyal")
 if rsi > 70:
     st.warning("⚠️ Overbought!")
 elif rsi < 30:
     st.success("✅ Oversold!")
 else:
     st.info("😐 Netral")
 st.write(f"RSI = {rsi:.2f}")
