import streamlit as st

# Konfigurasi halaman
st.set_page_config(page_title="Calculator", layout="centered", initial_sidebar_state="collapsed")

# Judul aplikasi
st.title("🧮 Kalkulator Sederhana")
st.markdown("---")

# Buat kolom untuk layout yang lebih baik
col1, col2 = st.columns(2)

with col1:
    # Input angka pertama
    angka1 = st.number_input("Masukkan angka pertama", value=0.0, format="%.2f")

with col2:
    # Input angka kedua
    angka2 = st.number_input("Masukkan angka kedua", value=0.0, format="%.2f")

# Pilih operasi
st.markdown("---")
st.subheader("Pilih Operasi")
operasi = st.radio(
    "Pilih operasi matematika:",
    ("➕ Penjumlahan", "➖ Pengurangan", "✖️ Perkalian", "➗ Pembagian", "🔢 Pangkat"),
    horizontal=True
)

# Lakukan perhitungan
st.markdown("---")
hasil = None

if operasi == "➕ Penjumlahan":
    hasil = angka1 + angka2
    operasi_nama = "Penjumlahan"
elif operasi == "➖ Pengurangan":
    hasil = angka1 - angka2
    operasi_nama = "Pengurangan"
elif operasi == "✖️ Perkalian":
    hasil = angka1 * angka2
    operasi_nama = "Perkalian"
elif operasi == "➗ Pembagian":
    if angka2 != 0:
        hasil = angka1 / angka2
        operasi_nama = "Pembagian"
    else:
        st.error("❌ Tidak bisa membagi dengan 0!")
        operasi_nama = None
elif operasi == "🔢 Pangkat":
    hasil = angka1 ** angka2
    operasi_nama = "Pangkat"

# Tampilkan hasil
if hasil is not None:
    st.success(f"✅ Hasil {operasi_nama}:")
    st.metric(
        label=f"{angka1} {operasi} {angka2}",
        value=f"{hasil:.2f}"
    )
    
    # Tampilkan detail perhitungan
    with st.expander("📋 Detail Perhitungan"):
        st.write(f"**Angka Pertama:** {angka1}")
        st.write(f"**Angka Kedua:** {angka2}")
        st.write(f"**Operasi:** {operasi_nama}")
        st.write(f"**Hasil:** {hasil:.2f}")

# Footer
st.markdown("---")
st.markdown(
    "<p style='text-align: center; color: gray;'>Dibuat dengan ❤️ menggunakan Streamlit</p>",
    unsafe_allow_html=True
)