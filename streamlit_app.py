import streamlit as st
import plotly.graph_objects as go
import pandas as pd
import numpy as np
from PIL import Image
import yfinance as yf

st.set_page_config(page_title="XAUUSD – Analisa & Scalping", layout="wide")
st.title("📊 XAUUSD – Analisa & Posisi Entri")

# === MENU PILIHAN ===
menu = st.sidebar.radio("Pilih Halaman",
    ["📈 Analisa Harga",
     "📚 Teori Scalping",
     "🖼️ Unggah Grafik Sendiri"])

# === HALAMAN 1: ANALISA HARGA ===
if menu == "📈 Analisa Harga":
    st.info("ℹ️ Data contoh untuk latihan")

    tanggal = pd.date_range(end=pd.Timestamp.today(), periods=60)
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

    harga_sekarang = df['Close'].iloc[-1]
    rsi_sekarang = df['RSI'].iloc[-1]
    harga_tertinggi = df['High'].tail(20).max()
    harga_terendah = df['Low'].tail(20).min()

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

    st.subheader("📉 Grafik Harga")
    fig = go.Figure()
    fig.add_trace(go.Candlestick(
        x=df.index, open=df['Open'], high=df['High'],
        low=df['Low'], close=df['Close'], name="Harga"
    ))
    fig.update_layout(xaxis_rangeslider_visible=False)
    st.plotly_chart(fig, use_container_width=True)

    st.subheader("📊 Indikator RSI")
    fig_rsi = go.Figure()
    fig_rsi.add_trace(go.Scatter(x=df.index, y=df['RSI'], name="RSI", line=dict(color='gold', width=2)))
    fig_rsi.add_hline(y=70, line_dash="dash", line_color="red", annotation_text="70")
    fig_rsi.add_hline(y=30, line_dash="dash", line_color="green", annotation_text="30")
    st.plotly_chart(fig_rsi, use_container_width=True)

    st.warning("⚠️ Catatan: Data contoh untuk latihan. Bukan sinyal trading nyata.")

# === HALAMAN 2: TEORI SCALPING ===
elif menu == "📚 Teori Scalping":
    st.header("📚 TEORI SCALPING")

    st.subheader("🔹 Apa Itu Scalping?")
    st.write("""
    > **Scalping = Trading super cepat.**
    Tujuannya: Ambil keuntungan kecil tapi **sering**, berkali-kali dalam sehari.
    Posisi dibuka & ditutup dalam hitungan **menit**, bukan hari.
    """)

    st.subheader("⏱️ Beda Scalping dengan Trading Harian")
    st.markdown("""
    | | **Scalping** | Trading Harian |
    |---|---|---|
    | Waktu pegang posisi | 1–15 menit | Jam–hari |
    | Target untung | Kecil | Lebih besar |
    | Jumlah transaksi | Banyak | Sedikit |
    | Risiko | Lebih tinggi | Lebih rendah |
    """)

    st.subheader("🎯 Prinsip Utama")
    st.success("""
    ✅ **Masuk cepat, keluar cepat.** Jangan tahan posisi kalau sinyal hilang
    ✅ **Untung kecil, tapi sering.** Sedikit demi sedikit jadi banyak
    ✅ **Potong rugi cepat.** Kalau salah, langsung tutup
    ✅ **Disiplin & sabar.** Tunggu momen yang jelas, jangan paksa masuk
    """)

    st.subheader("📊 Kerangka Waktu")
    st.info("""
    ⚡ **M1 (1 menit)** — paling cepat, paling sibuk & berisiko
    ⭐ **M5 (5 menit)** — paling populer untuk pemula
    🐢 **M15 (15 menit)** — lebih tenang, sinyal lebih jelas
    """)

    st.subheader("🟢🔴 Contoh Sinyal M5")
    st.markdown("""
    **✅ SYARAT BELI (BUY):**
    1. Harga buat dasar & puncak lebih tinggi
    2. RSI di atas 50, belum sampai 70
    3. Harga bergerak ke atas
    → **Masuk → Pasang Stop Loss kecil → Tutup saat untung**

    **✅ SYARAT JUAL (SELL):**
    1. Harga buat dasar & puncak lebih rendah
    2. RSI di bawah 50, belum sampai 30
    3. Harga bergerak ke bawah
    → **Masuk → Pasang Stop Loss kecil → Tutup saat untung**
    """)

    st.subheader("⚠️ Risiko & Aturan Emas")
    st.warning("""
    ❌ Jangan scalping kalau baru belajar — butuh latihan di akun DEMO dulu
    ❌ Sering masuk-keluar = biaya transaksi lebih banyak
    ❌ Jangan balas dendam kalau rugi — itu jebakan besar

    ✅ **Aturan Emas:**
    1. Selalu pakai Stop Loss
    2. Ambil untung cepat, jangan serakah
    3. Kalau ragu → TUNGGU
    4. Maksimal 2–3 kali sehari, jangan berlebihan
    5. Akun DEMO dulu sebelum uang asli
    """)

    st.info("💡 Scalping butuh fokus penuh. Mulai dari M15 dulu, pelan-pelan turun ke M5. Semangat! 💪")

# === HALAMAN 3: UNGGAH GRAFIK SENDIRI ===
elif menu == "🖼️ Unggah Grafik Sendiri":
    st.header("🖼️ Unggah Grafik Candlestick Sendiri")

    # === AMBIL HARGA XAUUSD SPOT ===
    st.subheader("💰 Harga Terkini XAUUSD")
    try:
        emas = yf.Ticker("XAUUSD=X")
        data_harga = emas.history(period='2d')
        harga_sekarang_real = round(data_harga['Close'].iloc[-1], 2)
        st.info(f"Harga saat ini: **$ {harga_sekarang_real}**")
        pakai_harga_real = st.checkbox("✅ Pakai harga di atas sebagai Harga Entri")
        if pakai_harga_real:
            harga_default = harga_sekarang_real
        else:
            harga_default = 3700.00
    except:
        st.warning("⚠️ Tidak bisa ambil harga terbaru. Silakan ketik manual dari grafik kamu.")
        harga_default = 3700.00

    st.write("---")
    st.subheader("📸 Unggah Foto Grafik")
    st.write("Unggah foto grafik kamu untuk referensi:")
    
    unggah = st.file_uploader("Pilih foto grafik", type=["jpg", "jpeg", "png"])

    if unggah is not None:
        gambar = Image.open(unggah)
        st.image(gambar, caption="Grafik kamu", use_column_width=True)

    st.write("---")
    st.subheader("✏️ Catat Rencana Trading")
    jenis_posisi = st.radio("Jenis Posisi", ["🟢 BUY", "🔴 SELL"])
    harga_entri = st.number_input("Harga Entri", value=harga_default, step=0.01)
    harga_tp = st.number_input("Harga TP (Take Profit)", 
        value=round(harga_default + 10.00, 2) if jenis_posisi == "🟢 BUY" else round(harga_default - 10.00, 2), 
        step=0.01)
    harga_sl = st.number_input("Harga SL (Stop Loss)", 
        value=round(harga_default - 10.00, 2) if jenis_posisi == "🟢 BUY" else round(harga_default + 10.00, 2), 
        step=0.01)

    jarak_tp = abs(harga_tp - harga_entri)
    jarak_sl = abs(harga_entri - harga_sl)
    rasio = round(jarak_tp / jarak_sl, 2) if jarak_sl != 0 else 0

    st.write("---")
    st.subheader("📊 Ringkasan")
    st.write(f"**Posisi:** {jenis_posisi}")
    st.write(f"**Entri:** ${harga_entri:.2f}")
    st.write(f"**TP:** ${harga_tp:.2f} | Jarak TP = {jarak_tp:.2f}")
    st.write(f"**SL:** ${harga_sl:.2f} | Jarak SL = {jarak_sl:.2f}")
    st.write(f"**Rasio R:R** = 1 : {rasio}")

    if jarak_tp >= jarak_sl:
        st.success("✅ Rasio Risk/Reward bagus!")
    else:
        st.warning("⚠️ Rasio Risk/Reward kurang bagus — periksa ulang TP & SL kamu")
