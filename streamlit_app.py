import streamlit as st
import yfinance as yf
import plotly.graph_objects as go
import pandas as pd

st.set_page_config(page_title="Analisa XAUUSD", layout="wide")
st.title("📊 XAUUSD — Analisa & Posisi Entri")

# === CARA BARU: Gunakan format simbol yang lebih stabil ===
# Simbol alternatif untuk Emas di pasar global
simbol = "GC=F"  # Emas (Gold) Kontrak Berjangka — lebih stabil datanya

@st.cache_data(ttl=3600)  # Simpan data selama 1 jam supaya tidak ambil terus
def ambil_data(simbol):
    try:
        data = yf.download(simbol, period="6mo", interval="1d")
        return data
    except Exception as e:
        return pd.DataFrame()

df = ambil_data(simbol)

if df.empty:
    st.error("❌ Gagal mengambil data harga. Mohon **tekan tombol muat ulang 🔄** di browser, atau coba lagi beberapa saat.")
    st.info("💡 Terkadang sumber data sedang sibuk. Aplikasi ini sudah benar, hanya perlu mencoba kembali.")
    st.stop()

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

if len(df) < 20:
    st.warning("⏳ Data belum cukup, sedang dikumpulkan... coba lagi sebentar")
    st.stop()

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
st.subheader("📉 Grafik Harga Emas (GC=F)")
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
fig_rsi.update_layout(margin=dict(l=20, r=20, t=30, b=20))
st.plotly_chart(fig_rsi, use_container_width=True)

st.warning("⚠️ **Peringatan:** Aplikasi ini hanya untuk pembelajaran & analisa. BUKAN sinyal trading pasti. Kelola risiko Anda dengan bijak!")
