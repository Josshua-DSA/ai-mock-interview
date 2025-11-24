"""
components/metrics.py - Komponen Metrik dan Kartu
"""
import streamlit as st
from utils.helpers import dapatkan_kelas_skor, dapatkan_emoji_skor

def render_metric_card(title, score, subtitle=None):
    """
    Render kartu metrik dengan gradient
    
    Args:
        title (str): Judul metrik
        score (float): Nilai skor (0-100)
        subtitle (str): Subtitle opsional
    """
    kelas_skor = dapatkan_kelas_skor(score)
    emoji_skor = dapatkan_emoji_skor(score)
    
    subtitle_html = f'<p style="margin:0;">{subtitle}</p>' if subtitle else ''
    
    st.markdown(f"""
    <div class="metric-card">
        <h2 style="margin:0;">{title}</h2>
        <h1 style="margin:0.5rem 0;" class="{kelas_skor}">
            {emoji_skor} {score:.1f}%
        </h1>
        {subtitle_html}
    </div>
    """, unsafe_allow_html=True)

def render_question_box(question):
    """
    Render kotak pertanyaan
    
    Args:
        question (str): Teks pertanyaan
    """
    st.markdown(f"""
    <div class="question-box">
        <h3 class="question-text">❓ {question}</h3>
    </div>
    """, unsafe_allow_html=True)

def render_skill_grid(skills, columns=5):
    """
    Render grid keahlian dalam badge
    
    Args:
        skills (list): List keahlian
        columns (int): Jumlah kolom
    """
    cols = st.columns(columns)
    for idx, skill in enumerate(skills):
        with cols[idx % columns]:
            skill_name = skill if isinstance(skill, str) else skill.get("skill", "")
            st.markdown(
                f'<span class="skill-badge">{skill_name.title()}</span>',
                unsafe_allow_html=True
            )