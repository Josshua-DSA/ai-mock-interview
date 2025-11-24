"""
config/settings.py - Konfigurasi Aplikasi
"""

# Konfigurasi halaman Streamlit
PAGE_CONFIG = {
    "page_title": "Sistem Interview AI",
    "page_icon": "🎯",
    "layout": "wide",
    "initial_sidebar_state": "expanded"
}

# Daftar halaman
PAGES = [
    "🏠 Beranda",
    "📄 Analisis CV",
    "💼 Pengaturan Job",
    "🎤 Interview",
    "📊 Hasil"
]

# Konfigurasi skor
SCORE_THRESHOLDS = {
    "excellent": 80,
    "good": 60,
    "average": 40
}

# Emoji untuk skor
SCORE_EMOJIS = {
    "excellent": "🌟",
    "good": "👍",
    "average": "😐",
    "poor": "📉"
}

# Konfigurasi interview
INTERVIEW_CONFIG = {
    "min_answer_length": 10,
    "recommended_word_count_min": 100,
    "recommended_word_count_max": 200,
    "estimated_time_per_question": 3  # menit
}

# Format file yang didukung
SUPPORTED_FILE_TYPES = ['txt', 'pdf']