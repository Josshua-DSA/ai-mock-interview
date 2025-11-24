"""
app.py - File Utama Aplikasi
"""
import streamlit as st
from config.settings import PAGE_CONFIG
from components.sidebar import render_sidebar
from components.styles import load_custom_css
from utils.session_manager import init_session_state
from pages import beranda, analisis_cv, pengaturan_job, interview, hasil

# Konfigurasi halaman
st.set_page_config(**PAGE_CONFIG)

# Load CSS
load_custom_css()

# Inisialisasi session state
init_session_state()

def main():
    """Fungsi utama aplikasi"""
    
    # Render sidebar dan dapatkan halaman yang dipilih
    halaman = render_sidebar()
    
    # Header
    st.markdown('<h1 class="main-header">🎯 Sistem Interview AI Mock</h1>', 
                unsafe_allow_html=True)
    st.markdown("---")
    
    # Router halaman
    if halaman == "🏠 Beranda":
        beranda.render()
    elif halaman == "📄 Analisis CV":
        analisis_cv.render()
    elif halaman == "💼 Pengaturan Job":
        pengaturan_job.render()
    elif halaman == "🎤 Interview":
        interview.render()
    elif halaman == "📊 Hasil":
        hasil.render()

if __name__ == "__main__":
    main()