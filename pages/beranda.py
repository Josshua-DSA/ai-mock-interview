"""
pages/beranda.py - Halaman Beranda
"""
import streamlit as st

def render():
    """Render halaman beranda"""
    
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        st.image("https://img.icons8.com/clouds/200/000000/conference-call.png", width=200)
        
        st.markdown("## Selamat Datang di Sistem Interview AI! 👋")
        
        st.markdown("""
        ### 🚀 Cara Kerja
        
        1. **📄 Upload CV Anda**
           - Upload resume/CV dalam format teks atau PDF
           - AI kami akan mengekstrak keahlian, pengalaman, dan kualifikasi
        
        2. **💼 Atur Persyaratan Pekerjaan**
           - Masukkan deskripsi pekerjaan
           - Tentukan keahlian dan pengalaman yang dibutuhkan
        
        3. **🎤 Mulai Interview Mock**
           - Jawab pertanyaan interview yang dihasilkan AI
           - Dapatkan feedback real-time pada respon Anda
        
        4. **📊 Lihat Hasil**
           - Analisis komprehensif performa Anda
           - Skor kesesuaian pekerjaan
           - Identifikasi kesenjangan keahlian
           - Rekomendasi perbaikan
        
        ### 🎯 Fitur
        
        - ✅ **Text Mining CV** - Ekstraksi keahlian otomatis
        - ✅ **Skor Kesesuaian Job** - Cocokkan profil dengan persyaratan pekerjaan
        - ✅ **Analisis Kualitas Jawaban** - Feedback real-time
        - ✅ **Deteksi Keahlian Lemah** - Identifikasi area untuk perbaikan
        - ✅ **Laporan Komprehensif** - Unduh analisis detail
        
        ---
        
        ### 🔥 Mulai Sekarang
        
        Klik **📄 Analisis CV** di sidebar untuk memulai!
        """)
        
        if st.button("🚀 Mulai Sekarang", use_container_width=True):
            st.info("Silakan pilih **📄 Analisis CV** di sidebar untuk memulai!")
