import streamlit as st
import pandas as pd
import os

# Konfigurasi halaman
st.set_page_config(
    page_title="Aplikasi Bon Hutang",
    page_icon="💰",
    layout="wide"
)

# Nama file
FILE_DATA = "hutang.csv"

# Membuat file jika belum ada
if not os.path.exists(FILE_DATA):
    df_awal = pd.DataFrame(
        columns=["Nama", "Tanggal", "Keterangan", "Jumlah"]
    )
    df_awal.to_csv(FILE_DATA, index=False)

# Membaca data
df = pd.read_csv(FILE_DATA)

# Judul
st.title("💰 Aplikasi Pencatatan Bon Hutang")
st.markdown("---")

# Form input
with st.form("form_hutang"):
    st.subheader("➕ Tambah Data Hutang")

    col1, col2 = st.columns(2)

    with col1:
        nama = st.text_input("Nama Peminjam")

    with col2:
        tanggal = st.date_input("Tanggal")

    keterangan = st.text_area("Keterangan")

    jumlah = st.number_input(
        "Jumlah Hutang (Rp)",
        min_value=0,
        step=1000
    )

    simpan = st.form_submit_button("💾 Simpan")

    if simpan:
        data_baru = pd.DataFrame({
            "Nama": [nama],
            "Tanggal": [tanggal],
            "Keterangan": [keterangan],
            "Jumlah": [jumlah]
        })

        df = pd.concat([df, data_baru], ignore_index=True)
        df.to_csv(FILE_DATA, index=False)

        st.success("Data berhasil disimpan!")
        st.rerun()

# Menampilkan data
st.subheader("📋 Daftar Bon Hutang")

if len(df) > 0:

    st.dataframe(
        df,
        use_container_width=True
    )

    total_hutang = df["Jumlah"].sum()

    st.metric(
        label="Total Hutang",
        value=f"Rp {total_hutang:,.0f}"
    )

    st.markdown("---")

    st.subheader("🗑 Hapus Data")

    index_hapus = st.selectbox(
        "Pilih Data",
        df.index
    )

    if st.button("Hapus Data"):
        df = df.drop(index_hapus)
        df.to_csv(FILE_DATA, index=False)
        st.success("Data berhasil dihapus!")
        st.rerun()

else:
    st.info("Belum ada data hutang.")