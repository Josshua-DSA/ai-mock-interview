"""
services/report_service.py - Service untuk Report Generation
"""
import streamlit as st
from datetime import datetime

def generate_laporan(rata_skor):
    """
    Generate data laporan lengkap
    
    Args:
        rata_skor (dict): Dictionary rata-rata skor
        
    Returns:
        dict: Data laporan lengkap
    """
    laporan = {
        'tanggal_interview': datetime.now().isoformat(),
        'info_kandidat': {
            'cv_dianalisis': st.session_state.analisis_cv is not None,
            'total_keahlian': st.session_state.analisis_cv['summary']['total_skills'] if st.session_state.analisis_cv else 0,
            'tahun_pengalaman': st.session_state.analisis_cv['summary']['years_experience'] if st.session_state.analisis_cv else 0
        },
        'info_job': st.session_state.deskripsi_pekerjaan,
        'kesesuaian_job': st.session_state.kesesuaian_job if hasattr(st.session_state, 'kesesuaian_job') else {},
        'performa_interview': {
            'total_pertanyaan': len(st.session_state.jawaban),
            'rata_kualitas_keseluruhan': rata_skor['keseluruhan'],
            'rata_kedalaman_teknis': rata_skor['teknis'],
            'rata_koherensi': rata_skor['koherensi'],
            'rata_kejelasan': rata_skor['kejelasan']
        },
        'jawaban': [
            {
                'nomor_pertanyaan': no_p + 1,
                'pertanyaan': data['pertanyaan'],
                'jawaban': data['jawaban'],
                'analisis': data['analisis'],
                'timestamp': data['timestamp']
            }
            for no_p, data in st.session_state.jawaban.items()
        ],
        'rekomendasi': []
    }
    
    return laporan

def tampilkan_rekomendasi(rata_skor, job_fit):
    """
    Tampilkan rekomendasi dan langkah selanjutnya
    
    Args:
        rata_skor (dict): Dictionary rata-rata skor
        job_fit (dict): Data kesesuaian job
    """
    st.markdown("---")
    st.markdown("### 💡 Rekomendasi & Langkah Selanjutnya")
    
    rekomendasi = generate_rekomendasi_list(rata_skor, job_fit)
    
    for rec in rekomendasi:
        st.success(rec)
    
    # Action items
    tampilkan_action_items()

def generate_rekomendasi_list(rata_skor, job_fit):
    """Generate list rekomendasi"""
    rekomendasi = []
    
    # Berdasarkan rata-rata skor
    if rata_skor['keseluruhan'] < 60:
        rekomendasi.append("📚 **Latihan Lebih Banyak**: Performa keseluruhan Anda bisa ditingkatkan. Pertimbangkan untuk latihan interview mock lebih banyak.")
    
    if rata_skor['teknis'] < 60:
        rekomendasi.append("🔧 **Perkuat Keahlian Teknis**: Fokus pada pengembangan pengetahuan teknis yang lebih mendalam di bidang Anda.")
    
    if rata_skor['koherensi'] < 60:
        rekomendasi.append("✍️ **Tingkatkan Komunikasi**: Kerjakan struktur jawaban Anda agar lebih jelas dan koheren.")
    
    if rata_skor['kejelasan'] < 60:
        rekomendasi.append("🎯 **Lebih Ringkas**: Latihan memberikan jawaban yang jelas dan ringkas tanpa kata-kata pengisi.")
    
    # Berdasarkan job fit
    if job_fit and job_fit.get('missing_skills'):
        skills_str = ', '.join(job_fit['missing_skills'][:3])
        rekomendasi.append(f"🎓 **Pelajari Keahlian Baru**: Pertimbangkan untuk mempelajari {skills_str} agar lebih sesuai dengan persyaratan pekerjaan.")
    
    if job_fit and job_fit.get('weak_skills'):
        skills_str = ', '.join(job_fit['weak_skills'][:3])
        rekomendasi.append(f"💪 **Perkuat Keahlian yang Ada**: Fokus untuk mendapatkan lebih banyak pengalaman dengan {skills_str}.")
    
    # Rekomendasi sukses
    if rata_skor['keseluruhan'] >= 80:
        rekomendasi.append("🌟 **Kerja Bagus**: Anda sudah siap dengan baik! Terus latihan untuk mempertahankan level ini.")
    
    if not rekomendasi:
        rekomendasi.append("✅ **Teruskan**: Performa Anda solid. Terus asah kemampuan interview Anda.")
    
    return rekomendasi

def tampilkan_action_items():
    """Tampilkan action items"""
    st.markdown("### ✅ Item Aksi")
    
    item_aksi = [
        "Review dan latihan jawaban untuk pertanyaan yang lebih lemah",
        "Pelajari topik terkait keahlian teknis yang kurang",
        "Latihan metode STAR untuk pertanyaan behavioral",
        "Lakukan interview mock dengan rekan atau mentor",
        "Update CV untuk highlight keahlian dan pencapaian yang relevan"
    ]
    
    for item in item_aksi:
        st.checkbox(item, key=f"aksi_{item[:20]}")