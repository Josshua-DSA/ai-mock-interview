"""
pages/interview.py - Halaman Interview
"""
import streamlit as st
from datetime import datetime
from config.settings import INTERVIEW_CONFIG
from components.metrics import render_question_box
from services.interview_service import analisis_jawaban, tampilkan_analisis_jawaban
from utils.helpers import hitung_jumlah_kata

def render():
    """Render halaman interview"""
    
    st.markdown('<h2 class="sub-header">🎤 Interview Mock</h2>', unsafe_allow_html=True)
    
    # Validasi job sudah diatur
    if not st.session_state.deskripsi_pekerjaan:
        st.warning("⚠️ Silakan atur persyaratan pekerjaan terlebih dahulu!")
        if st.button("Ke Pengaturan Job"):
            st.info("Pilih **💼 Pengaturan Job** di sidebar")
        return
    
    # Cek status interview
    if not st.session_state.interview_dimulai:
        render_interview_intro()
    else:
        render_interview_questions()

def render_interview_intro():
    """Render intro sebelum mulai interview"""
    st.markdown("### 🎯 Siap Memulai Interview Mock Anda?")
    
    total_pertanyaan = len(st.session_state.pertanyaan_interview)
    estimasi_waktu = total_pertanyaan * INTERVIEW_CONFIG['estimated_time_per_question']
    
    st.info(f"""
    **Detail Interview:**
    - Posisi: {st.session_state.deskripsi_pekerjaan.get('judul', 'N/A')}
    - Jumlah Pertanyaan: {total_pertanyaan}
    - Estimasi Waktu: {estimasi_waktu} menit
    
    **Tips:**
    - Jawab seperti dalam interview sungguhan
    - Luangkan waktu untuk berpikir sebelum menjawab
    - Berikan contoh spesifik
    - Target {INTERVIEW_CONFIG['recommended_word_count_min']}-{INTERVIEW_CONFIG['recommended_word_count_max']} kata per jawaban
    """)
    
    if st.button("🚀 Mulai Interview", use_container_width=True, type="primary"):
        st.session_state.interview_dimulai = True
        st.session_state.indeks_pertanyaan_sekarang = 0
        st.session_state.jawaban = {}
        st.rerun()

def render_interview_questions():
    """Render pertanyaan interview"""
    total_pertanyaan = len(st.session_state.pertanyaan_interview)
    idx_sekarang = st.session_state.indeks_pertanyaan_sekarang
    
    # Progress bar
    st.progress(idx_sekarang / total_pertanyaan)
    st.markdown(f"**Pertanyaan {idx_sekarang + 1} dari {total_pertanyaan}**")
    
    if idx_sekarang < total_pertanyaan:
        pertanyaan = st.session_state.pertanyaan_interview[idx_sekarang]
        
        # Tampilkan pertanyaan
        render_question_box(pertanyaan)
        
        # Input jawaban
        jawaban = st.text_area(
            "Jawaban Anda",
            height=200,
            placeholder="Ketik jawaban Anda di sini...",
            key=f"jawaban_{idx_sekarang}"
        )
        
        # Word count
        jumlah_kata = hitung_jumlah_kata(jawaban)
        st.caption(f"Jumlah kata: {jumlah_kata} (Disarankan: {INTERVIEW_CONFIG['recommended_word_count_min']}-{INTERVIEW_CONFIG['recommended_word_count_max']} kata)")
        
        # Tombol navigasi
        render_navigation_buttons(idx_sekarang, total_pertanyaan, pertanyaan, jawaban)
        
        # Tampilkan analisis jika sudah disimpan
        if idx_sekarang in st.session_state.jawaban:
            tampilkan_analisis_jawaban(st.session_state.jawaban[idx_sekarang]['analisis'])

def render_navigation_buttons(idx, total, pertanyaan, jawaban):
    """Render tombol navigasi interview"""
    col1, col2, col3 = st.columns([1, 1, 1])
    
    # Tombol Previous
    with col1:
        if idx > 0:
            if st.button("⬅️ Sebelumnya"):
                st.session_state.indeks_pertanyaan_sekarang -= 1
                st.rerun()
    
    # Tombol Save
    with col2:
        if st.button("💾 Simpan Jawaban", use_container_width=True):
            simpan_jawaban(idx, pertanyaan, jawaban)
    
    # Tombol Next/Finish
    with col3:
        if idx < total - 1:
            if st.button("Berikutnya ➡️"):
                if idx not in st.session_state.jawaban:
                    st.warning("Silakan simpan jawaban Anda terlebih dahulu!")
                else:
                    st.session_state.indeks_pertanyaan_sekarang += 1
                    st.rerun()
        else:
            if st.button("🏁 Selesai Interview"):
                if idx not in st.session_state.jawaban:
                    st.warning("Silakan simpan jawaban Anda terlebih dahulu!")
                else:
                    st.session_state.interview_dimulai = False
                    st.success("🎉 Interview selesai! Cek halaman Hasil.")
                    st.balloons()

def simpan_jawaban(idx, pertanyaan, jawaban):
    """Simpan dan analisis jawaban"""
    if not jawaban or len(jawaban.strip()) < INTERVIEW_CONFIG['min_answer_length']:
        st.error("Silakan berikan jawaban yang lebih detail!")
        return
    
    with st.spinner("Menganalisis jawaban Anda..."):
        analisis = analisis_jawaban(
            jawaban,
            st.session_state.deskripsi_pekerjaan['keahlian_dibutuhkan'][:3]
        )
        
        if analisis:
            st.session_state.jawaban[idx] = {
                'pertanyaan': pertanyaan,
                'jawaban': jawaban,
                'analisis': analisis,
                'timestamp': datetime.now().isoformat()
            }
            st.success("✅ Jawaban tersimpan!")
        else:
            st.error("❌ Gagal menganalisis jawaban")
