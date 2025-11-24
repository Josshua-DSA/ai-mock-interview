"""
services/cv_service.py - Service untuk CV Analysis
"""
import streamlit as st

def analisis_cv_lengkap(teks_cv):
    """
    Analisis CV lengkap menggunakan engine
    
    Args:
        teks_cv (str): Teks CV
        
    Returns:
        dict: Hasil analisis CV
    """
    try:
        engine = st.session_state.engine
        analisis = engine.analyze_cv(teks_cv)
        st.session_state.analisis_cv = analisis
        return analisis
    except Exception as e:
        st.error(f"Error dalam analisis CV: {str(e)}")
        return None

def tampilkan_hasil_analisis(analisis):
    """
    Tampilkan hasil analisis CV
    
    Args:
        analisis (dict): Hasil analisis dari engine
    """
    st.markdown("---")
    st.markdown("### 📊 Hasil Analisis")
    
    # Metrik ringkasan
    tampilkan_summary_metrics(analisis['summary'])
    
    # Keahlian teratas
    tampilkan_top_skills(analisis['skills'])
    
    # Keahlian berkategori
    tampilkan_categorized_skills(analisis['skills'])
    
    # Detail pengalaman
    if analisis['experience']['companies']:
        tampilkan_experience_details(analisis['experience'])
    
    # Keywords
    tampilkan_keywords(analisis['keywords'])

def tampilkan_summary_metrics(summary):
    """Tampilkan metrik ringkasan"""
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Total Keahlian", summary['total_skills'], delta="Diekstrak")
    
    with col2:
        st.metric("Tahun Pengalaman", f"{summary['years_experience']} tahun", 
                 delta="Terdeteksi")
    
    with col3:
        st.metric("Perusahaan", summary['companies_count'], delta="Ditemukan")
    
    with col4:
        st.metric("Peran", summary['roles_count'], delta="Teridentifikasi")

def tampilkan_top_skills(skills_data):
    """Tampilkan keahlian teratas"""
    st.markdown("### 🎯 Keahlian Teratas")
    
    cols = st.columns(5)
    for idx, skill in enumerate(skills_data['top_skills'][:10]):
        with cols[idx % 5]:
            st.markdown(
                f'<span class="skill-badge">{skill["skill"].title()}</span>',
                unsafe_allow_html=True
            )

def tampilkan_categorized_skills(skills_data):
    """Tampilkan keahlian berkategori"""
    st.markdown("### 📂 Keahlian per Kategori")
    
    for kategori, skills in skills_data['categorized'].items():
        with st.expander(f"{kategori.replace('_', ' ').title()} ({len(skills)})"):
            st.write(", ".join([s.title() for s in skills]))

def tampilkan_experience_details(experience):
    """Tampilkan detail pengalaman"""
    st.markdown("### 💼 Detail Pengalaman")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("**Perusahaan:**")
        for company in experience['companies']:
            st.write(f"- {company}")
    
    with col2:
        st.markdown("**Peran:**")
        for role in experience['roles']:
            st.write(f"- {role.title()}")

def tampilkan_keywords(keywords):
    """Tampilkan keywords"""
    st.markdown("### 🔑 Istilah Kunci")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("**Istilah Teknis:**")
        if keywords['technical_terms']:
            for term in keywords['technical_terms'][:10]:
                st.write(f"- {term.title()}")
        else:
            st.write("Tidak ada istilah teknis terdeteksi")
    
    with col2:
        st.markdown("**Kata Kerja Aksi:**")
        if keywords['action_verbs']:
            for verb in keywords['action_verbs'][:10]:
                st.write(f"- {verb.title()}")
        else:
            st.write("Tidak ada kata kerja aksi terdeteksi")