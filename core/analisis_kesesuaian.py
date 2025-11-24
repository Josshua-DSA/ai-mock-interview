"""
core/analisis_kesesuaian.py
============================
Module untuk analisis kesesuaian kandidat dengan pekerjaan
"""

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

class JobFitAnalyzer:
    """Class untuk menganalisis kesesuaian kandidat dengan pekerjaan"""
    
    def __init__(self):
        """Inisialisasi analyzer"""
        self.vectorizer = TfidfVectorizer(max_features=100, stop_words='english')
    
    def analisis_kesesuaian(self, cv_text, job_description, required_skills, min_years,
                           cv_skills=None, candidate_years=0):
        """Analisis kesesuaian kandidat dengan pekerjaan"""
        
        if cv_skills is None:
            from .ekstrak_keahlian import SkillExtractor
            extractor = SkillExtractor()
            skills_data = extractor.ekstrak_keahlian(cv_text)
            cv_skills = [s['skill'] for s in skills_data['semua']]
        
        if candidate_years == 0:
            from .parsing_pengalaman import ExperienceParser
            parser = ExperienceParser()
            exp_data = parser.parse_pengalaman(cv_text)
            candidate_years = exp_data['total_tahun']
        
        matched_skills = [s for s in required_skills if s.lower() in cv_skills]
        missing_skills = [s for s in required_skills if s.lower() not in cv_skills]
        
        skill_match_score = len(matched_skills) / len(required_skills) if required_skills else 0
        experience_match_score = min(candidate_years / min_years, 1.0) if min_years > 0 else 1.0
        
        try:
            similarity_score = self._hitung_similarity(cv_text, job_description)
        except:
            similarity_score = 0.5
        
        weak_skills = self._deteksi_keahlian_lemah(cv_text, required_skills)
        education_match_score = self._skor_pendidikan(cv_text)
        
        overall_score = (
            skill_match_score * 0.40 +
            experience_match_score * 0.25 +
            similarity_score * 0.20 +
            education_match_score * 0.15
        )
        
        return {
            'overall_score': overall_score,
            'skill_match_score': skill_match_score,
            'experience_match_score': experience_match_score,
            'education_match_score': education_match_score,
            'similarity_score': similarity_score,
            'matched_skills': matched_skills,
            'missing_skills': missing_skills,
            'weak_skills': weak_skills,
            'candidate_years': candidate_years,
            'required_years': min_years
        }
    
    def _hitung_similarity(self, text1, text2):
        """Hitung similarity score"""
        try:
            tfidf_matrix = self.vectorizer.fit_transform([text1, text2])
            similarity = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])[0][0]
            return float(similarity)
        except:
            return 0.5
    
    def _deteksi_keahlian_lemah(self, cv_text, required_skills):
        """Deteksi keahlian lemah"""
        import re
        weak_skills = []
        cv_lower = cv_text.lower()
        
        for skill in required_skills:
            skill_lower = skill.lower()
            pattern = r'\b' + re.escape(skill_lower) + r'\b'
            matches = re.findall(pattern, cv_lower)
            
            if 0 < len(matches) < 2:
                weak_skills.append(skill)
        
        return weak_skills
    
    def _skor_pendidikan(self, cv_text):
        """Skor pendidikan"""
        education_keywords = {
            'phd': 1.0, 'doctorate': 1.0, 'master': 0.9, 'mba': 0.9,
            'bachelor': 0.8, 'degree': 0.7, 'sarjana': 0.8,
            'magister': 0.9, 'doktor': 1.0, 's1': 0.8, 's2': 0.9, 's3': 1.0
        }
        
        cv_lower = cv_text.lower()
        max_score = 0
        
        for keyword, score in education_keywords.items():
            if keyword in cv_lower:
                max_score = max(max_score, score)
        
        return max_score if max_score > 0 else 0.5