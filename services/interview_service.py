"""
services/interview_service.py
==============================
Service untuk Interview (Enhanced dengan Question Bank Lengkap)
"""
import streamlit as st
from utils.helpers import dapatkan_emoji_skor


class QuestionBank:
    """Bank pertanyaan interview untuk berbagai posisi"""
    
    def __init__(self):
        """Inisialisasi bank pertanyaan dalam Bahasa Indonesia"""
        self.question_bank = {
            'software_engineer': [
                "Jelaskan pendekatan Anda dalam menyelesaikan bug yang kompleks di sistem production.",
                "Bagaimana cara Anda memastikan kualitas kode dalam project yang Anda kerjakan?",
                "Ceritakan tentang masalah teknis yang menantang yang pernah Anda selesaikan.",
                "Bagaimana Anda tetap update dengan teknologi dan framework terbaru?",
                "Jelaskan trade-off antara berbagai struktur data yang sering Anda gunakan.",
                "Bagaimana pengalaman Anda bekerja dalam tim development? Berikan contoh konkret.",
                "Apa metodologi pengembangan software yang Anda kuasai dan mengapa?",
                "Ceritakan tentang project coding terbesar yang pernah Anda kerjakan."
            ],
            'marketing_manager': [
                "Jelaskan proses Anda dalam mengembangkan strategi marketing untuk produk baru.",
                "Bagaimana cara Anda mengukur kesuksesan sebuah kampanye marketing?",
                "Ceritakan tentang pengalaman Anda memimpin tim dalam project marketing.",
                "Bagaimana Anda menangani keterbatasan budget dalam campaign marketing?",
                "Apa pendekatan Anda dalam memahami target audience dan perilaku konsumen?",
                "Jelaskan pengalaman Anda dengan digital marketing dan social media strategy.",
                "Bagaimana Anda menghadapi kompetitor yang memiliki budget lebih besar?",
                "Ceritakan tentang kampanye marketing paling sukses yang pernah Anda kelola."
            ],
            'data_analyst': [
                "Bagaimana pendekatan Anda dalam memulai project analisis data yang baru?",
                "Jelaskan pengalaman Anda dengan SQL dan tools visualisasi data.",
                "Bagaimana cara Anda menangani data yang missing atau tidak konsisten?",
                "Jelaskan bagaimana Anda mengkomunikasikan temuan teknis kepada stakeholder non-teknis.",
                "Apa proses Anda untuk memastikan akurasi dan kualitas data?",
                "Ceritakan tentang insight paling berharga yang pernah Anda temukan dari data.",
                "Bagaimana pengalaman Anda dengan statistical analysis dan predictive modeling?",
                "Jelaskan tools dan teknologi data analytics yang Anda kuasai."
            ],
            'customer_service': [
                "Bagaimana cara Anda menangani pelanggan yang marah atau tidak puas?",
                "Ceritakan pengalaman Anda menyelesaikan keluhan pelanggan yang kompleks.",
                "Apa yang Anda lakukan untuk memastikan kepuasan pelanggan?",
                "Bagaimana Anda memprioritaskan tugas ketika menghadapi banyak pelanggan sekaligus?",
                "Jelaskan pendekatan Anda dalam membangun hubungan jangka panjang dengan pelanggan.",
                "Bagaimana Anda tetap sabar dan profesional dalam situasi yang penuh tekanan?",
                "Ceritakan tentang feedback positif yang pernah Anda terima dari pelanggan.",
                "Apa yang membuat Anda passionate dalam melayani pelanggan?"
            ],
            'data_scientist': [
                "Jelaskan pendekatan Anda dalam membangun model machine learning dari awal.",
                "Bagaimana cara Anda menangani overfitting dalam model yang Anda buat?",
                "Ceritakan tentang project data science paling menantang yang pernah Anda kerjakan.",
                "Bagaimana Anda memilih fitur yang relevan untuk model prediktif?",
                "Jelaskan pengalaman Anda dengan big data dan tools yang Anda gunakan.",
                "Bagaimana Anda mengkomunikasikan hasil analisis data kepada tim non-teknis?",
                "Ceritakan tentang algoritma machine learning favorit Anda dan mengapa.",
                "Bagaimana Anda tetap update dengan perkembangan terbaru di bidang data science?"
            ],
            'data_engineer': [
                "Jelaskan pengalaman Anda dalam merancang dan mengimplementasikan data pipeline.",
                "Bagaimana cara Anda memastikan kualitas dan integritas data dalam sistem yang Anda bangun?",
                "Ceritakan tentang tantangan teknis terbesar yang pernah Anda hadapi sebagai data engineer.",
                "Bagaimana Anda mengoptimalkan performa query pada database besar?",
                "Jelaskan pengalaman Anda dengan teknologi big data seperti Hadoop atau Spark.",
                "Bagaimana Anda bekerja sama dengan data scientist dan analyst dalam tim?",
                "Ceritakan tentang sistem penyimpanan data yang pernah Anda rancang.",
                "Apa pendekatan Anda dalam menangani data streaming secara real-time?"
            ]
        }
    
    def get_questions_for_position(self, position):
        """
        Dapatkan pertanyaan untuk posisi tertentu
        
        Args:
            position (str): Nama posisi
            
        Returns:
            list: List pertanyaan
        """
        # Normalisasi nama posisi
        position_normalized = position.lower().replace(' ', '_').replace('-', '_')
        
        # Mapping variasi nama posisi
        position_mapping = {
            'software_engineer': ['software engineer', 'developer', 'programmer', 'software developer'],
            'marketing_manager': ['marketing manager', 'marketing', 'brand manager'],
            'data_analyst': ['data analyst', 'analyst', 'business analyst', 'bi analyst'],
            'customer_service': ['customer service', 'cs', 'customer support', 'support'],
            'data_scientist': ['data scientist', 'ml engineer', 'machine learning engineer'],
            'data_engineer': ['data engineer', 'big data engineer', 'etl engineer']
        }
        
        # Cari matching position
        for key, variations in position_mapping.items():
            if position_normalized in variations or any(v in position_normalized for v in variations):
                return self.question_bank.get(key, self.question_bank['software_engineer'])
        
        # Default fallback
        return self.question_bank.get(position_normalized, self.question_bank['software_engineer'])


def generate_pertanyaan_interview(peran_pekerjaan, keahlian=None):
    """
    Generate pertanyaan interview berdasarkan peran pekerjaan
    
    Args:
        peran_pekerjaan (str): Judul pekerjaan
        keahlian (list): List keahlian (opsional, untuk backward compatibility)
        
    Returns:
        list: List pertanyaan interview (8 pertanyaan)
    """
    question_bank = QuestionBank()
    
    # Dapatkan pertanyaan untuk posisi
    pertanyaan = question_bank.get_questions_for_position(peran_pekerjaan)
    
    return pertanyaan


def analisis_jawaban(jawaban, expected_keywords, position=None):
    """
    Analisis kualitas jawaban (Enhanced dengan position awareness)
    
    Args:
        jawaban (str): Teks jawaban
        expected_keywords (list): Kata kunci yang diharapkan
        position (str): Posisi pekerjaan (opsional)
        
    Returns:
        dict: Hasil analisis jawaban
    """
    try:
        engine = st.session_state.engine
        
        # Jika position diberikan, set di analyzer
        if position:
            engine.answer_analyzer.set_position(position)
        
        hasil = engine.analyze_answer(jawaban, expected_keywords)
        return hasil
    except Exception as e:
        st.error(f"Error dalam analisis jawaban: {str(e)}")
        return None


def tampilkan_analisis_jawaban(analisis):
    """
    Tampilkan hasil analisis jawaban (Enhanced dengan competency & rubric)
    
    Args:
        analisis (dict): Hasil analisis dari engine
    """
    st.markdown("---")
    st.markdown("### 📊 Analisis Jawaban")
    
    # Metrik utama
    col1, col2, col3 = st.columns(3)
    
    with col1:
        skor = analisis['overall_quality']
        st.metric("Kualitas Keseluruhan", f"{skor:.1f}/100", 
                 delta=dapatkan_emoji_skor(skor))
    
    with col2:
        st.metric("Kedalaman Teknis", f"{analisis['technical_depth']:.1f}/100")
    
    with col3:
        st.metric("Koherensi", f"{analisis['coherence_score']:.1f}/100")
    
    # Tampilkan Competency Analysis (jika ada)
    if 'competency_analysis' in analisis and analisis['competency_analysis']:
        st.markdown("---")
        st.markdown("### 💼 Analisis Kompetensi")
        
        comp_analysis = analisis['competency_analysis']
        overall_comp = comp_analysis.get('overall_competency_score', 0)
        
        st.metric("Skor Kompetensi Keseluruhan", f"{overall_comp:.1f}/100",
                 delta=dapatkan_emoji_skor(overall_comp))
        
        # Detail per kompetensi
        with st.expander("📋 Detail Kompetensi"):
            for comp_name, comp_data in comp_analysis.items():
                if isinstance(comp_data, dict) and 'score' in comp_data:
                    col1, col2, col3 = st.columns([2, 1, 1])
                    
                    with col1:
                        st.write(f"**{comp_name.replace('_', ' ').title()}**")
                    with col2:
                        st.write(f"{comp_data['score']:.1f}/100")
                    with col3:
                        matches = comp_data.get('total_matches', 0)
                        st.write(f"✓ {int(matches)} match")
    
    # Metrik detail standar
    with st.expander("📈 Lihat Metrik Detail"):
        col1, col2 = st.columns(2)
        
        with col1:
            st.write(f"**Skor Panjang:** {analisis['length_score']:.1f}/100")
            st.write(f"**Skor Kejelasan:** {analisis['clarity_score']:.1f}/100")
            st.write(f"**Cakupan Kata Kunci:** {analisis['keyword_coverage']:.1f}/100")
        
        with col2:
            st.write(f"**Skor Verbositas:** {analisis['verbosity_score']:.1f}/100")
            st.write(f"**Skor Sentimen:** {analisis.get('sentiment_score', 0):.2f}")
    
    # Rubric Assessment (jika ada)
    if 'overall_assessment' in analisis:
        st.markdown("---")
        st.markdown("### 🎯 Penilaian Keseluruhan")
        
        assessment = analisis['overall_assessment']
        level = assessment.get('level', 'cukup')
        description = assessment.get('description', '')
        feedback_list = assessment.get('feedback', [])
        
        # Color-coded assessment
        if level == 'sangat_baik':
            st.success(f"**{level.replace('_', ' ').title()}**: {description}")
        elif level == 'baik':
            st.info(f"**{level.replace('_', ' ').title()}**: {description}")
        elif level == 'cukup':
            st.warning(f"**{level.replace('_', ' ').title()}**: {description}")
        else:
            st.error(f"**{level.replace('_', ' ').title()}**: {description}")
        
        # Feedback detail
        if feedback_list:
            st.markdown("**Feedback:**")
            for fb in feedback_list:
                st.write(f"- {fb}")
    else:
        # Fallback ke feedback lama
        tampilkan_feedback_jawaban(analisis['overall_quality'])


def tampilkan_feedback_jawaban(skor):
    """
    Tampilkan feedback berdasarkan skor (Fallback function)
    
    Args:
        skor (float): Skor keseluruhan
    """
    st.markdown("### 💬 Feedback")
    
    if skor >= 85:
        st.success("🌟 Jawaban sangat baik! Terstruktur dengan baik dan komprehensif.")
    elif skor >= 70:
        st.info("👍 Jawaban bagus. Pertimbangkan untuk menambahkan contoh lebih spesifik.")
    elif skor >= 55:
        st.warning("😐 Jawaban cukup. Cobalah lebih detail dan koheren.")
    else:
        st.error("📉 Perlu perbaikan. Fokus pada kejelasan dan kedalaman teknis.")


def get_position_from_job_title(job_title):
    """
    Extract standardized position dari job title
    
    Args:
        job_title (str): Judul pekerjaan
        
    Returns:
        str: Standardized position key
    """
    title_lower = job_title.lower()
    
    # Mapping
    if any(word in title_lower for word in ['software', 'developer', 'programmer', 'engineer', 'backend', 'frontend', 'fullstack']):
        return 'software_engineer'
    elif any(word in title_lower for word in ['marketing', 'brand', 'campaign']):
        return 'marketing_manager'
    elif 'data scientist' in title_lower or 'ml engineer' in title_lower or 'machine learning' in title_lower:
        return 'data_scientist'
    elif 'data engineer' in title_lower or 'big data' in title_lower or 'etl' in title_lower:
        return 'data_engineer'
    elif 'data analyst' in title_lower or 'analyst' in title_lower or 'bi' in title_lower:
        return 'data_analyst'
    elif any(word in title_lower for word in ['customer service', 'cs', 'support', 'customer']):
        return 'customer_service'
    else:
        return 'software_engineer'  # Default