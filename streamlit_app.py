import streamlit as st
import yfinance as yf
import plotly.graph_objects as go

st.title("📊 Analisa XAUUSD")

# Ambil data
pair = "XAUUSD=X"
df = yf.download(pair, start="2025-01-01")

# Hitung RSI secara manual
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

# Tampilkan grafik
st.subheader("Grafik Harga XAUUSD")
fig = go.Figure(data=[go.Candlestick(
    x=df.index,
    open=df['Open'],
    high=df['High'],
    low=df['Low'],
    close=df['Close']
)])
st.plotly_chart(fig, use_container_width=True)

# Tampilkan RSI
rsi_terakhir = df['RSI'].iloc[-1]
st.subheader("📈 Nilai RSI (14)")
st.metric("RSI Saat Ini", f"{rsi_terakhir:.2f}")

# Sinyal
st.subheader("🤖 Sinyal")
if rsi_terakhir > 70:
    st.warning("⚠️ **Overbought** — Harga sudah tinggi, hati-hati beli di sini")
elif rsi_terakhir < 30:
    st.success("✅ **Oversold** — Harga sudah rendah, potensi pemulihan")
else:
    st.info("😐 **Netral** — Tidak ada sinyal kuat")

# Tampilkan tabel data terbaru
st.subheader("📊 Data Terbaru")
st.dataframe(df[['Close', 'RSI']].tail(5))
