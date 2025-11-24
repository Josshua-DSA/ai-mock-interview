"""
services/job_service.py - Service untuk Job Analysis
"""
import streamlit as st
from components.metrics import render_metric_card
from utils.helpers import dapatkan_kelas_skor, dapatkan_emoji_skor

def simpan_dan_analisis_job(teks_cv, desk_job, keahlian_dibutuhkan, min_tahun):
    """
    Simpan data job dan analisis kesesuaian
    
    Args:
        teks_cv (str): Teks CV
        desk_job (str): Deskripsi pekerjaan
        keahlian_dibutuhkan (list): List keahlian yang dibutuhkan
        min_tahun (int): Minimum tahun pengalaman
        
    Returns:
        dict: Hasil analisis kesesuaian job
    """
    try:
        engine = st.session_state.engine
        hasil = engine.analyze_job_fit(teks_cv, desk_job, keahlian_dibutuhkan, min_tahun)
        return hasil
    except Exception as e:
        st.error(f"Error dalam analisis job: {str(e)}")
        return None

def tampilkan_hasil_kesesuaian(job_fit):
    """
    Tampilkan hasil analisis kesesuaian job
    
    Args:
        job_fit (dict): Hasil analisis kesesuaian
    """
    st.markdown("---")
    st.markdown("### 📊 Analisis Kesesuaian Job")
    
    # Skor keseluruhan
    tampilkan_overall_score(job_fit)
    
    # Skor detail
    tampilkan_detailed_scores(job_fit)
    
    # Analisis keahlian
    tampilkan_skill_analysis(job_fit)
    
    # Keahlian lemah
    if job_fit['weak_skills']:
        tampilkan_weak_skills(job_fit['weak_skills'])
    
    # Rekomendasi
    tampilkan_job_recommendations(job_fit)

def tampilkan_overall_score(job_fit):
    """Tampilkan skor keseluruhan"""
    skor = job_fit['overall_score'] * 100
    render_metric_card("Skor Kesesuaian Job Keseluruhan", skor)

def tampilkan_detailed_scores(job_fit):
    """Tampilkan skor detail"""
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Kecocokan Keahlian", 
                 f"{job_fit['skill_match_score']*100:.1f}%", 
                 delta="Tingkat Kecocokan")
    
    with col2:
        st.metric("Kecocokan Pengalaman", 
                 f"{job_fit['experience_match_score']*100:.1f}%", 
                 delta="Persyaratan")
    
    with col3:
        st.metric("Kecocokan Pendidikan", 
                 f"{job_fit['education_match_score']*100:.1f}%", 
                 delta="Kualifikasi")
    
    with col4:
        st.metric("Kemiripan Teks", 
                 f"{job_fit['similarity_score']*100:.1f}%", 
                 delta="Kecocokan CV-JD")

def tampilkan_skill_analysis(job_fit):
    """Tampilkan analisis keahlian"""
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### ✅ Keahlian yang Cocok")
        if job_fit['matched_skills']:
            for skill in job_fit['matched_skills']:
                st.success(f"✓ {skill.title()}")
        else:
            st.write("Tidak ada keahlian yang cocok ditemukan")
    
    with col2:
        st.markdown("### ❌ Keahlian yang Kurang")
        if job_fit['missing_skills']:
            for skill in job_fit['missing_skills']:
                st.error(f"✗ {skill.title()}")
        else:
            st.success("Semua keahlian yang dibutuhkan cocok!")

def tampilkan_weak_skills(weak_skills):
    """Tampilkan keahlian lemah"""
    st.markdown("### ⚠️ Keahlian Lemah (Perlu Ditingkatkan)")
    for skill in weak_skills:
        st.warning(f"⚡ {skill.title()}")

def tampilkan_job_recommendations(job_fit):
    """Tampilkan rekomendasi berdasarkan job fit"""
    st.markdown("### 💡 Rekomendasi")
    
    skor = job_fit['overall_score'] * 100
    
    if skor >= 80:
        st.success("🌟 Kecocokan sangat baik! Anda sangat memenuhi kualifikasi untuk posisi ini.")
    elif skor >= 60:
        st.info("👍 Kecocokan bagus! Pertimbangkan untuk memperkuat keahlian yang kurang.")
    elif skor >= 40:
        st.warning("😐 Kecocokan sedang. Fokus pada pengembangan keahlian utama yang kurang.")
    else:
        st.error("📉 Kecocokan rendah. Kesenjangan keahlian signifikan terdeteksi.")
    
    if job_fit['missing_skills']:
        st.write("**Prioritas Keahlian untuk Dikembangkan:**")
        for skill in job_fit['missing_skills'][:5]:
            st.write(f"- {skill.title()}")