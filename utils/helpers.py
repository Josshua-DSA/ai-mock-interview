"""
utils/helpers.py - Fungsi-fungsi Helper
"""
from config.settings import SCORE_THRESHOLDS, SCORE_EMOJIS

def dapatkan_kelas_skor(skor):
    """
    Dapatkan kelas CSS berdasarkan skor
    
    Args:
        skor (float): Nilai skor (0-100)
        
    Returns:
        str: Nama kelas CSS
    """
    if skor >= SCORE_THRESHOLDS["excellent"]:
        return "score-excellent"
    elif skor >= SCORE_THRESHOLDS["good"]:
        return "score-good"
    elif skor >= SCORE_THRESHOLDS["average"]:
        return "score-average"
    else:
        return "score-poor"

def dapatkan_emoji_skor(skor):
    """
    Dapatkan emoji berdasarkan skor
    
    Args:
        skor (float): Nilai skor (0-100)
        
    Returns:
        str: Emoji yang sesuai
    """
    if skor >= SCORE_THRESHOLDS["excellent"]:
        return SCORE_EMOJIS["excellent"]
    elif skor >= SCORE_THRESHOLDS["good"]:
        return SCORE_EMOJIS["good"]
    elif skor >= SCORE_THRESHOLDS["average"]:
        return SCORE_EMOJIS["average"]
    else:
        return SCORE_EMOJIS["poor"]

def format_skill_badges(skills, max_display=10):
    """
    Format list keahlian menjadi badge HTML
    
    Args:
        skills (list): List keahlian
        max_display (int): Maksimal keahlian yang ditampilkan
        
    Returns:
        str: HTML string dengan badge
    """
    html = ""
    for skill in skills[:max_display]:
        skill_name = skill if isinstance(skill, str) else skill.get("skill", "")
        html += f'<span class="skill-badge">{skill_name.title()}</span>'
    return html

def hitung_jumlah_kata(teks):
    """
    Hitung jumlah kata dalam teks
    
    Args:
        teks (str): Teks yang akan dihitung
        
    Returns:
        int: Jumlah kata
    """
    return len(teks.split()) if teks else 0
