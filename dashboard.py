import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Konfigurasi Halaman Dashboard
st.set_page_config(page_title="Dashboard Responden", layout="wide")

# --- MEMBACA DATA ---
# Menggunakan cache agar data tidak di-load ulang setiap kali user mengklik filter
@st.cache_data
def load_data():
    # Membaca data dari file Excel yang nanti juga harus di-upload ke GitHub
    return pd.read_excel("Data responden.xlsx")

try:
    df = load_data()
    
    # --- MAIN DASHBOARD ---
    st.title("📊 Interactive Responden Dashboard")
    st.markdown("Dashboard interaktif untuk menganalisis data responden.")
    st.markdown("---")

    # Tampilkan Ringkasan Data (Metrics)
    col1, col2 = st.columns(2)
    with col1:
        st.metric(label="Total Responden", value=len(df))
    with col2:
        st.metric(label="Jumlah Kolom Data", value=len(df.columns))

    st.markdown("---")

    # Tampilkan Data Mentah
    st.subheader("📋 Data Detail Responden")
    st.dataframe(df)
    
    # --- SCRIPT VISUALISASI CUSTOM ---
    # Catatan: Anda bisa menambahkan grafik matplotlib/seaborn di sini
    # Contoh:
    # st.subheader("Grafik Contoh")
    # fig, ax = plt.subplots()
    # sns.countplot(data=df, x=df.columns[0], ax=ax) # Menggunakan kolom pertama sebagai contoh
    # st.pyplot(fig)

except Exception as e:
    st.error(f"Gagal memuat data. Pastikan file 'Data responden.xlsx' sudah di-upload ke GitHub dalam satu folder yang sama dengan dashboard.py. Error: {e}")
