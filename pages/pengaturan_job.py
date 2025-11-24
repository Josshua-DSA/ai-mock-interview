"""
pages/pengaturan_job.py - Halaman Pengaturan Job
"""
import streamlit as st
from services.job_service import simpan_dan_analisis_job, tampilkan_hasil_kesesuaian
from services.interview_service import generate_pertanyaan_interview

def render():
    """Render halaman pengaturan job"""
    
    st.markdown('<h2 class="sub-header">💼 Pengaturan Persyaratan Pekerjaan</h2>', 
                unsafe_allow_html=True)
    
    # Validasi CV sudah dianalisis
    if not st.session_state.analisis_cv:
        st.warning("⚠️ Silakan upload dan analisis CV Anda terlebih dahulu!")
        if st.button("Ke Analisis CV"):
            st.info("Pilih **📄 Analisis CV** di sidebar")
        return
    
    # Form input job
    data_job = render_job_form()
    
    # Simpan dan analisis
    if st.button("💾 Simpan & Analisis Kesesuaian Job", use_container_width=True, type="primary"):
        proses_job_data(data_job)
    
    # Tampilkan hasil kesesuaian
    if hasattr(st.session_state, 'kesesuaian_job') and st.session_state.kesesuaian_job:
        tampilkan_hasil_kesesuaian(st.session_state.kesesuaian_job)

def render_job_form():
    """Render form input data pekerjaan"""
    
    # Deskripsi pekerjaan
    st.markdown("### Deskripsi Pekerjaan")
    desk_job = st.text_area(
        "Masukkan deskripsi pekerjaan",
        height=200,
        placeholder="Paste deskripsi pekerjaan di sini..."
    )
    
    # Detail pekerjaan
    col1, col2 = st.columns(2)
    
    with col1:
        judul_job = st.text_input("Pekerjaan", 
                                   placeholder="contoh: Senior Software Engineer")
        min_tahun = st.number_input("Minimum Tahun Pengalaman", 
                                     min_value=0, max_value=30, value=3)
    
    with col2:
        lokasi_job = st.text_input("Lokasi", placeholder="contoh: Remote, Jakarta")
        range_gaji = st.text_input("Range Gaji (Opsional)", 
                                    placeholder="contoh: Rp 10jt - 20jt")
    
    # Keahlian yang dibutuhkan
    st.markdown("### Keahlian yang Dibutuhkan")
    st.info("💡 Masukkan keahlian dipisahkan dengan koma")
    
    input_keahlian = st.text_area(
        "Keahlian yang Dibutuhkan",
        placeholder="contoh: Python, R, SQL, JavaScript, React, Node.js, AWS, Docker, Airflow, Colab, Jupyter, Git, Linux, Apache, Hadoop",
        height=100
    )
    
    # Parse keahlian
    keahlian_dibutuhkan = [s.strip().lower() for s in input_keahlian.split(',') if s.strip()]
    
    # Tampilkan keahlian yang terdeteksi
    if keahlian_dibutuhkan:
        st.write(f"**Terdeteksi {len(keahlian_dibutuhkan)} keahlian:**")
        cols = st.columns(5)
        for idx, keahlian in enumerate(keahlian_dibutuhkan):
            with cols[idx % 5]:
                st.markdown(f'<span class="skill-badge">{keahlian.title()}</span>', 
                           unsafe_allow_html=True)
    
    return {
        'deskripsi': desk_job,
        'judul': judul_job,
        'lokasi': lokasi_job,
        'min_tahun': min_tahun,
        'range_gaji': range_gaji,
        'keahlian_dibutuhkan': keahlian_dibutuhkan
    }

def proses_job_data(data_job):
    """Proses data pekerjaan dan lakukan analisis"""
    
    if not data_job['deskripsi']:
        st.error("Silakan masukkan deskripsi pekerjaan!")
        return
    
    if not data_job['keahlian_dibutuhkan']:
        st.error("Silakan masukkan keahlian yang dibutuhkan!")
        return
    
    with st.spinner("Menganalisis kesesuaian job..."):
        try:
            # Simpan data job
            st.session_state.deskripsi_pekerjaan = data_job
            
            # Analisis kesesuaian
            hasil = simpan_dan_analisis_job(
                st.session_state.teks_cv,
                data_job['deskripsi'],
                data_job['keahlian_dibutuhkan'],
                data_job['min_tahun']
            )
            
            if hasil:
                st.session_state.kesesuaian_job = hasil
                
                # Generate pertanyaan interview
                st.session_state.pertanyaan_interview = generate_pertanyaan_interview(
                    data_job['judul'],
                    data_job['keahlian_dibutuhkan']
                )
                
                st.success("✅ Persyaratan job disimpan dan dianalisis!")
            else:
                st.error("❌ Gagal menganalisis kesesuaian job")
                
        except Exception as e:
            st.error(f"Error: {str(e)}")