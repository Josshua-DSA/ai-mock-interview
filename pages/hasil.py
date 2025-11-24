"""
pages/hasil.py - Halaman Hasil Interview
"""
import streamlit as st
from components.metrics import render_metric_card
from services.report_service import generate_laporan, tampilkan_rekomendasi
from utils.session_manager import reset_session

def render():
    """Render halaman hasil"""
    
    st.markdown('<h2 class="sub-header">📊 Hasil Interview & Laporan</h2>', 
                unsafe_allow_html=True)
    
    # Validasi ada data interview
    if not st.session_state.jawaban:
        st.warning("⚠️ Tidak ada data interview. Silakan selesaikan interview terlebih dahulu!")
        if st.button("Ke Interview"):
            st.info("Pilih **🎤 Interview** di sidebar")
        return
    
    # Hitung rata-rata skor
    rata_skor = hitung_rata_rata_skor()
    
    # Tampilkan performa keseluruhan
    render_overall_performance(rata_skor)
    
    # Tampilkan analisis per pertanyaan
    render_per_question_analysis()
    
    # Tampilkan ringkasan kesesuaian job
    if hasattr(st.session_state, 'kesesuaian_job') and st.session_state.kesesuaian_job:
        render_job_fit_summary()
    
    # Tampilkan rekomendasi
    tampilkan_rekomendasi(rata_skor, st.session_state.kesesuaian_job)
    
    # Section unduh laporan
    render_download_section(rata_skor)
    
    # Tombol reset
    render_reset_button()

def hitung_rata_rata_skor():
    """Hitung rata-rata semua skor"""
    semua_analisis = [data['analisis'] for data in st.session_state.jawaban.values()]
    
    return {
        'keseluruhan': sum(a['overall_quality'] for a in semua_analisis) / len(semua_analisis),
        'teknis': sum(a['technical_depth'] for a in semua_analisis) / len(semua_analisis),
        'koherensi': sum(a['coherence_score'] for a in semua_analisis) / len(semua_analisis),
        'kejelasan': sum(a['clarity_score'] for a in semua_analisis) / len(semua_analisis)
    }

def render_overall_performance(rata_skor):
    """Render performa keseluruhan"""
    st.markdown("### 🎯 Performa Keseluruhan")
    
    # Metrik dalam kolom
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Kualitas Keseluruhan", f"{rata_skor['keseluruhan']:.1f}/100")
    with col2:
        st.metric("Kedalaman Teknis", f"{rata_skor['teknis']:.1f}/100")
    with col3:
        st.metric("Koherensi", f"{rata_skor['koherensi']:.1f}/100")
    with col4:
        st.metric("Kejelasan", f"{rata_skor['kejelasan']:.1f}/100")
    
    # Kartu ringkasan
    render_metric_card(
        "Ringkasan Performa Interview",
        rata_skor['keseluruhan'],
        f"Pertanyaan Dijawab: {len(st.session_state.jawaban)}"
    )

def render_per_question_analysis():
    """Render analisis per pertanyaan"""
    st.markdown("---")
    st.markdown("### 📝 Analisis Per Pertanyaan")
    
    for idx, (no_p, data) in enumerate(st.session_state.jawaban.items()):
        with st.expander(f"Pertanyaan {no_p + 1}: {data['pertanyaan'][:80]}..."):
            st.markdown(f"**Pertanyaan:** {data['pertanyaan']}")
            st.markdown(f"**Jawaban Anda:**")
            st.info(data['jawaban'])
            
            analisis = data['analisis']
            
            # Metrik
            col1, col2, col3 = st.columns(3)
            
            with col1:
                st.metric("Kualitas", f"{analisis['overall_quality']:.1f}/100")
                st.metric("Panjang", f"{analisis['length_score']:.1f}/100")
            
            with col2:
                st.metric("Teknis", f"{analisis['technical_depth']:.1f}/100")
                st.metric("Koherensi", f"{analisis['coherence_score']:.1f}/100")
            
            with col3:
                st.metric("Kejelasan", f"{analisis['clarity_score']:.1f}/100")
                st.metric("Kata Kunci", f"{analisis['keyword_coverage']:.1f}/100")
            
            # Feedback
            skor_kualitas = analisis['overall_quality']
            if skor_kualitas >= 80:
                st.success("🌟 Jawaban sangat baik!")
            elif skor_kualitas >= 60:
                st.info("👍 Jawaban bagus dengan ruang untuk perbaikan")
            else:
                st.warning("⚠️ Pertimbangkan untuk merevisi jawaban ini")

def render_job_fit_summary():
    """Render ringkasan kesesuaian job"""
    st.markdown("---")
    st.markdown("### 💼 Ringkasan Kesesuaian Job")
    
    job_fit = st.session_state.kesesuaian_job
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("**Analisis Kecocokan:**")
        st.write(f"- Kesesuaian Keseluruhan: {job_fit['overall_score']*100:.1f}%")
        st.write(f"- Kecocokan Keahlian: {job_fit['skill_match_score']*100:.1f}%")
        st.write(f"- Kecocokan Pengalaman: {job_fit['experience_match_score']*100:.1f}%")
        st.write(f"- Keahlian yang Cocok: {len(job_fit['matched_skills'])}")
    
    with col2:
        st.markdown("**Analisis Kesenjangan:**")
        st.write(f"- Keahlian yang Kurang: {len(job_fit['missing_skills'])}")
        st.write(f"- Keahlian Lemah: {len(job_fit['weak_skills'])}")
        
        if job_fit['missing_skills']:
            st.write("**Keahlian Utama yang Kurang:**")
            for keahlian in job_fit['missing_skills'][:3]:
                st.write(f"  • {keahlian.title()}")

def render_download_section(rata_skor):
    """Render section download laporan"""
    st.markdown("---")
    st.markdown("### 📥 Unduh Laporan")
    
    # Generate laporan
    data_laporan = generate_laporan(rata_skor)
    
    # Tombol download JSON
    import json
    json_str = json.dumps(data_laporan, indent=2, ensure_ascii=False)
    st.download_button(
        label="📥 Unduh Laporan Lengkap (JSON)",
        data=json_str,
        file_name=f"laporan_interview_{data_laporan['tanggal_interview'][:10]}.json",
        mime="application/json",
        use_container_width=True
    )

def render_reset_button():
    """Render tombol reset"""
    st.markdown("---")
    if st.button("🔄 Mulai Interview Baru", use_container_width=True):
        reset_session()
        st.success("✅ Sesi dibersihkan! Anda bisa memulai interview baru.")
        st.rerun()