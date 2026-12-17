import streamlit as st
import yfinance as yf
import plotly.graph_objects as go
import pandas as pd

st.title("📊 Analisa XAUUSD")

# Ambil data lebih banyak supaya RSI bisa dihitung
pair = "XAUUSD=X"
df = yf.download(pair, period="3mo", interval="1d")

# Cek apakah data sudah ada
if df.empty:
    st.error("❌ Data belum tersedia, silakan coba lagi nanti")
    st.stop()

# Hitung RSI
def hitung_rsi(data, periode=14):
    delta = data['Close'].diff()
    gain = delta.where(delta > 0, 0)
    loss = -delta.where(delta < 0, 0)
    avg_gain = gain.rolling(window=periode).mean()
    avg_loss = loss.rolling(window=periode).mean()
    rs = avg_gain / avg_loss
    rsi = 100 - (100 / (1 + rs))
    return rsi

df['RSI'] = hitung_rsi(df)

# Hapus baris yang masih kosong
df = df.dropna()

if len(df) < 15:
    st.warning("⏳ Mengumpulkan data... coba lagi sebentar")
    st.stop()

# Grafik
st.subheader("Grafik Harga XAUUSD")
fig = go.Figure(data=[go.Candlestick(
    x=df.index,
    open=df['Open'],
    high=df['High'],
    low=df['Low'],
    close=df['Close']
)])
st.plotly_chart(fig, use_container_width=True)

# RSI
rsi_terakhir = df['RSI'].iloc[-1]
st.subheader("📈 Nilai RSI (14)")
st.metric("RSI Saat Ini", f"{rsi_terakhir:.2f}")

# Sinyal
st.subheader("🤖 Sinyal")
if rsi_terakhir > 70:
    st.warning("⚠️ **Overbought** — Harga sudah tinggi")
elif rsi_terakhir < 30:
    st.success("✅ **Oversold** — Harga sudah rendah")
else:
    st.info("😐 **Netral** — Tidak ada sinyal kuat")

# Data terbaru
st.subheader("📊 Data Terbaru")
st.dataframe(df[['Close', 'RSI']].tail(5))
