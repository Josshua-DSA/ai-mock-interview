"""
core/text_mining.py
====================
Main Text Mining Engine - Koordinator semua modul

Ini adalah file utama yang menggabungkan semua modul text mining.
File ini PENDEK dan mudah dibaca karena semua logic ada di modul terpisah.
"""

from turtle import position
import numpy as np
from .ekstrak_keahlian import SkillExtractor
from .parsing_pengalaman import ExperienceParser
from .analisis_kualitas import AnswerQualityAnalyzer
from .analisis_kesesuaian import JobFitAnalyzer
from .fungsi_utility import ekstrak_keywords, extract_contact_info, filter_technical_terms, filter_action_verbs


class TextMiningEngine:
    """
    Main engine untuk semua operasi text mining
    
    Class ini hanya koordinasi - semua logic ada di modul lain.
    Ini membuat kode mudah dibaca dan di-maintain.
    """
    
    def __init__(self, default_position='software_engineer'):  # ← TAMBAH PARAMETER
        """Inisialisasi engine"""
        self.skill_extractor = SkillExtractor()
        self.experience_parser = ExperienceParser()
        self.answer_analyzer = AnswerQualityAnalyzer(position=default_position)  # ← UPDATE
        self.job_fit_analyzer = JobFitAnalyzer()
        self.default_position = default_position  # ← TAMBAH
    
    def analyze_cv(self, cv_text):
        """
        Analisis CV lengkap
        
        Args:
            cv_text (str): Teks CV
            
        Returns:
            dict: Hasil analisis lengkap
        """
        # Ekstrak keahlian
        skills_data = self.skill_extractor.ekstrak_keahlian(cv_text)
        
        # Parse pengalaman
        experience_data = self.experience_parser.parse_pengalaman(cv_text)
        
        # Ekstrak keywords
        keywords = ekstrak_keywords(cv_text)
        
        # Ekstrak contact info (opsional)
        contact_info = extract_contact_info(cv_text)
        
        # Compile hasil
        return {
            'skills': {
                'top_skills': skills_data['semua'][:20],
                'categorized': skills_data['berkategori'],
                'total': len(skills_data['semua'])
            },
            'experience': {
                'total_years': experience_data['total_tahun'],
                'companies': experience_data['perusahaan'],
                'roles': experience_data['peran'],
                'periods': experience_data['periode']
            },
            'keywords': keywords,
            'contact': contact_info,
            'summary': {
                'total_skills': len(skills_data['semua']),
                'years_experience': experience_data['total_tahun'],
                'companies_count': len(experience_data['perusahaan']),
                'roles_count': len(experience_data['peran'])
            }
        }
    
    def analyze_answer(self, answer, expected_keywords=None, position=None):
        """
        Analisis kualitas jawaban interview
        
        Args:
            answer (str): Jawaban kandidat
            expected_keywords (list): Kata kunci yang diharapkan
            
        Returns:
            dict: Analisis kualitas jawaban
        """
        return self.answer_analyzer.analisis_jawaban(
            answer, 
            expected_keywords,
            position=position or self.default_position  # ← UPDATE
        )
    
    def analyze_job_fit(self, cv_text, job_description, required_skills, min_years):
        """
        Analisis kesesuaian kandidat dengan pekerjaan
        
        Args:
            cv_text (str): Teks CV
            job_description (str): Deskripsi pekerjaan
            required_skills (list): List keahlian yang dibutuhkan
            min_years (int): Minimum tahun pengalaman
            
        Returns:
            dict: Analisis kesesuaian
        """
        # Ekstrak data yang dibutuhkan
        skills_data = self.skill_extractor.ekstrak_keahlian(cv_text)
        cv_skills = [s['skill'] for s in skills_data['semua']]
        
        exp_data = self.experience_parser.parse_pengalaman(cv_text)
        candidate_years = exp_data['total_tahun']
        
        # Analisis kesesuaian
        return self.job_fit_analyzer.analisis_kesesuaian(
            cv_text=cv_text,
            job_description=job_description,
            required_skills=required_skills,
            min_years=min_years,
            cv_skills=cv_skills,
            candidate_years=candidate_years
        )
    
    def batch_analyze_answers(self, answers_dict, expected_keywords_list=None):
        """
        Analisis batch untuk multiple jawaban
        
        Args:
            answers_dict (dict): {question_id: answer_text}
            expected_keywords_list (dict): {question_id: [keywords]}
            
        Returns:
            dict: Hasil analisis untuk semua jawaban
        """
        hasil_batch = {}
        
        for question_id, answer in answers_dict.items():
            keywords = None
            if expected_keywords_list and question_id in expected_keywords_list:
                keywords = expected_keywords_list[question_id]
            
            hasil_batch[question_id] = self.analyze_answer(answer, keywords)
        
        # Hitung rata-rata
        if hasil_batch:
            avg_scores = {
                'overall_quality': np.mean([h['overall_quality'] for h in hasil_batch.values()]),
                'technical_depth': np.mean([h['technical_depth'] for h in hasil_batch.values()]),
                'clarity_score': np.mean([h['clarity_score'] for h in hasil_batch.values()]),
                'coherence_score': np.mean([h['coherence_score'] for h in hasil_batch.values()])
            }
            hasil_batch['averages'] = avg_scores
        
        return hasil_batch
    
    def generate_summary(self, cv_analysis, job_fit_analysis=None):
        """
        Generate ringkasan analisis
        
        Args:
            cv_analysis (dict): Hasil analisis CV
            job_fit_analysis (dict): Hasil analisis job fit (opsional)
            
        Returns:
            str: Ringkasan dalam bentuk teks
        """
        summary_parts = []
        
        # Ringkasan CV
        summary_parts.append("=== RINGKASAN PROFIL KANDIDAT ===\n")
        summary_parts.append(f"Total Keahlian: {cv_analysis['summary']['total_skills']}")
        summary_parts.append(f"Pengalaman: {cv_analysis['summary']['years_experience']} tahun")
        summary_parts.append(f"Jumlah Perusahaan: {cv_analysis['summary']['companies_count']}")
        
        # Top skills
        if cv_analysis['skills']['top_skills']:
            summary_parts.append("\nKeahlian Utama:")
            for skill in cv_analysis['skills']['top_skills'][:5]:
                summary_parts.append(f"  - {skill['skill'].title()} (skor: {skill['skor']})")
        
        # Job fit jika ada
        if job_fit_analysis:
            summary_parts.append("\n=== KESESUAIAN PEKERJAAN ===\n")
            summary_parts.append(f"Skor Keseluruhan: {job_fit_analysis['overall_score']*100:.1f}%")
            summary_parts.append(f"Kecocokan Keahlian: {job_fit_analysis['skill_match_score']*100:.1f}%")
            summary_parts.append(f"Kecocokan Pengalaman: {job_fit_analysis['experience_match_score']*100:.1f}%")
            
            if job_fit_analysis['matched_skills']:
                summary_parts.append("\nKeahlian yang Cocok:")
                for skill in job_fit_analysis['matched_skills']:
                    summary_parts.append(f"  ✓ {skill.title()}")
            
            if job_fit_analysis['missing_skills']:
                summary_parts.append("\nKeahlian yang Kurang:")
                for skill in job_fit_analysis['missing_skills']:
                    summary_parts.append(f"  ✗ {skill.title()}")
        
        return "\n".join(summary_parts)


# ============================================================================
# BACKWARD COMPATIBILITY
# ============================================================================
# Untuk kompatibilitas dengan kode lama yang mungkin import langsung

__all__ = [
    'TextMiningEngine',
    'SkillExtractor',
    'ExperienceParser',
    'AnswerQualityAnalyzer',
    'JobFitAnalyzer'
]