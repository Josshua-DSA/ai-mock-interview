"""
utils/session_manager.py - Manajemen Session State
"""
import streamlit as st
from core import TextMiningEngine

def init_session_state():
    """Inisialisasi semua session state yang diperlukan"""
    
    # Engine
    if 'engine' not in st.session_state:
        st.session_state.engine = TextMiningEngine()
    
    # Data CV
    if 'teks_cv' not in st.session_state:
        st.session_state.teks_cv = None
    
    if 'analisis_cv' not in st.session_state:
        st.session_state.analisis_cv = None
    
    # Data Pekerjaan
    if 'deskripsi_pekerjaan' not in st.session_state:
        st.session_state.deskripsi_pekerjaan = None
    
    if 'kesesuaian_job' not in st.session_state:
        st.session_state.kesesuaian_job = None
    
    # Data Interview
    if 'pertanyaan_interview' not in st.session_state:
        st.session_state.pertanyaan_interview = []
    
    if 'indeks_pertanyaan_sekarang' not in st.session_state:
        st.session_state.indeks_pertanyaan_sekarang = 0
    
    if 'jawaban' not in st.session_state:
        st.session_state.jawaban = {}
    
    if 'interview_dimulai' not in st.session_state:
        st.session_state.interview_dimulai = False

def reset_session():
    """Reset semua session state"""
    st.session_state.teks_cv = None
    st.session_state.analisis_cv = None
    st.session_state.deskripsi_pekerjaan = None
    st.session_state.kesesuaian_job = None
    st.session_state.pertanyaan_interview = []
    st.session_state.indeks_pertanyaan_sekarang = 0
    st.session_state.jawaban = {}
    st.session_state.interview_dimulai = False

def get_session_status():
    """Dapatkan status session untuk ditampilkan"""
    return {
        "cv_uploaded": st.session_state.teks_cv is not None,
        "cv_analyzed": st.session_state.analisis_cv is not None,
        "job_set": st.session_state.deskripsi_pekerjaan is not None,
        "interview_done": len(st.session_state.jawaban) > 0
    }