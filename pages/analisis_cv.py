"""
pages/analisis_cv.py - Halaman Analisis CV
"""
import streamlit as st
from utils.file_handler import ekstrak_teks_dari_upload
from components.metrics import render_skill_grid
from services.cv_service import analisis_cv_lengkap, tampilkan_hasil_analisis

def render():
    """Render halaman analisis CV"""
    
    st.markdown('<h2 class="sub-header">📄 Analisis CV</h2>', unsafe_allow_html=True)
    
    # Step 1: Upload CV
    render_upload_section()
    
    # Step 2: Analisis CV
    if st.session_state.teks_cv:
        render_analysis_section()
    
    # Step 3: Tampilkan Hasil
    if st.session_state.analisis_cv:
        tampilkan_hasil_analisis(st.session_state.analisis_cv)

def render_upload_section():
    """Render section upload CV"""
    st.markdown("### Langkah 1: Upload CV Anda")
    
    # File uploader
    file_upload = st.file_uploader(
        "Pilih file CV Anda (TXT, PDF)",
        type=['txt', 'pdf'],
        help="Upload resume/CV Anda untuk dianalisis"
    )
    
    # Opsi input manual
    with st.expander("Atau paste teks CV Anda di sini"):
        cv_manual = st.text_area("Teks CV", height=300)
        if st.button("Gunakan Teks Ini"):
            st.session_state.teks_cv = cv_manual
            st.success("✅ Teks CV berhasil dimuat!")
    
    # Proses file upload
    if file_upload:
        teks_cv = ekstrak_teks_dari_upload(file_upload)
        if teks_cv:
            st.session_state.teks_cv = teks_cv
            st.success("✅ CV berhasil diupload!")
            
            with st.expander("Preview Teks CV"):
                st.text_area("Konten CV", teks_cv, height=200, disabled=True)

def render_analysis_section():
    """Render section analisis CV"""
    st.markdown("### Langkah 2: Analisis CV")
    
    if st.button("🔍 Analisis CV", use_container_width=True, type="primary"):
        with st.spinner("Menganalisis CV... Mohon tunggu..."):
            try:
                hasil = analisis_cv_lengkap(st.session_state.teks_cv)
                if hasil:
                    st.success("✅ Analisis selesai!")
                else:
                    st.error("❌ Gagal menganalisis CV")
            except Exception as e:
                st.error(f"Error menganalisis CV: {str(e)}")