"""
components/sidebar.py - Komponen Sidebar
"""
import streamlit as st
from config.settings import PAGES
from utils.session_manager import get_session_status

def render_sidebar():
    """
    Render sidebar navigasi
    
    Returns:
        str: Halaman yang dipilih
    """
    with st.sidebar:
        # Logo
        st.image("https://img.icons8.com/fluency/96/000000/interview.png", width=80)
        st.title("Navigasi")
        
        # Menu navigasi
        halaman = st.radio("Pilih Halaman", PAGES, index=0)
        
        st.markdown("---")
        
        # Informasi
        render_about_section()
        
        st.markdown("---")
        
        # Status
        render_status_section()
        
        return halaman

def render_about_section():
    """Render section about di sidebar"""
    st.markdown("### Tentang")
    st.info("""
    Sistem interview mock berbasis AI yang:
    - Menganalisis CV Anda
    - Mencocokkan persyaratan pekerjaan
    - Melakukan interview simulasi
    - Memberikan feedback detail
    """)

def render_status_section():
    """Render section status di sidebar"""
    st.markdown("### Status")
    
    status = get_session_status()
    status_items = [
        ("CV Diupload", status["cv_uploaded"]),
        ("CV Dianalisis", status["cv_analyzed"]),
        ("Job Diatur", status["job_set"]),
        ("Interview Selesai", status["interview_done"])
    ]
    
    for item, completed in status_items:
        if completed:
            st.success(f"✅ {item}")
        else:
            st.warning(f"⏳ {item}")