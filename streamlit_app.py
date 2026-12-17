import streamlit as st
import plotly.graph_objects as go
import pandas as pd

st.set_page_config(page_title="Analisa XAUUSD", layout="wide")
st.title("📊 XAUUSD — Analisa & Posisi Entri")

# === DATA CONTOH (selalu siap, tidak butuh internet) ===
st.info("ℹ️ Menggunakan data contoh untuk latihan. Nanti bisa diganti data asli.")

# Buat data contoh
tanggal = pd.date_range(end=pd.Timestamp.today(), periods=60)
import numpy as np
np.random.seed(42)
harga = 2500 + np.cumsum(np.random.randn(60) * 8)

df = pd.DataFrame({
    'Date': tanggal,
    'Open': harga + np.random.randn(60)*3,
    'High': harga + abs(np.random.randn(60)*6),
    'Low': harga - abs(np.random.randn(60)*6),
    'Close': harga
})
df.set_index('Date', inplace=True)

# Hitung RSI
def hitung_rsi(data, periode=14):
    delta = data['Close'].diff()
    gain = delta.where(delta > 0, 0)
    loss = -delta.where(delta < 0, 0)
    avg_gain = gain.rolling(window=periode).mean()
    avg_loss = loss.rolling(window=periode).mean()
    rs = avg_gain / avg_loss
    return 100 - (100 / (1 + rs))

df['RSI'] = hitung_rsi(df)
df = df.dropna()

# Data terbaru
harga_sekarang = df['Close'].iloc[-1]
rsi_sekarang = df['RSI'].iloc[-1]
harga_tertinggi = df['High'].tail(20).max()
harga_terendah = df['Low'].tail(20).min()

# === TENTUKAN POSISI ENTRI ===
st.subheader("🎯 Saran Posisi Entri")

if rsi_sekarang < 30 and harga_sekarang <= harga_terendah * 1.01:
    posisi = "🟢 **BELI / BUY**"
    alasan = "RSI di area jenuh jual + Harga di zona rendah"
elif rsi_sekarang > 70 and harga_sekarang >= harga_tertinggi * 0.99:
    posisi = "🔴 **JUAL / SELL**"
    alasan = "RSI di area jenuh beli + Harga di zona tinggi"
else:
    posisi = "🟡 **TUNGGU / WAIT**"
    alasan = "Belum ada sinyal kuat, sabar menunggu konfirmasi"

st.markdown(f"### {posisi}")
st.info(alasan)

col1, col2, col3 = st.columns(3)
with col1:
    st.metric("💰 Harga Sekarang", f"${harga_sekarang:.2f}")
with col2:
    st.metric("📈 RSI (14)", f"{rsi_sekarang:.1f}")
with col3:
    st.metric("📊 Rentang 20 Hari", f"${harga_terendah:.2f} — ${harga_tertinggi:.2f}")

# Grafik Harga
st.subheader("📉 Grafik Harga")
fig = go.Figure()
fig.add_trace(go.Candlestick(
    x=df.index, open=df['Open'], high=df['High'],
    low=df['Low'], close=df['Close'], name="Harga"
))
fig.update_layout(xaxis_rangeslider_visible=False)
st.plotly_chart(fig, use_container_width=True)

# Grafik RSI
st.subheader("📊 Indikator RSI")
fig_rsi = go.Figure()
fig_rsi.add_trace(go.Scatter(x=df.index, y=df['RSI'], name="RSI", line=dict(color='gold', width=2)))
fig_rsi.add_hline(y=70, line_dash="dash", line_color="red", annotation_text="70")
fig_rsi.add_hline(y=30, line_dash="dash", line_color="green", annotation_text="30")
st.plotly_chart(fig_rsi, use_container_width=True)

st.warning("⚠️ **Catatan:** Ini data contoh untuk latihan. Untuk data asli, butuh koneksi yang bisa akses sumber data harga. Logikanya sudah benar semua!")
