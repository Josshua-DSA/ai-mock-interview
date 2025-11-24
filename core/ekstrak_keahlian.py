"""
core/ekstrak_keahlian.py
========================
Module untuk ekstraksi keahlian dari teks CV
"""

import re

class SkillExtractor:
    """Class untuk mengekstrak keahlian dari teks CV"""
    
    def __init__(self):
        """Inisialisasi dengan database keahlian"""
        self.skill_database = {
            'bahasa_pemrograman': [
                'python', 'java', 'javascript', 'typescript', 'c++', 'c#', 'php',
                'ruby', 'go', 'rust', 'swift', 'kotlin', 'scala', 'r','sql', 'html',
                'css', 'shell', 'bash', 'powershell', 'perl', 'matlab', 'dart',
                'matlab', 'perl', 'shell', 'bash', 'powershell'
            ],
            'framework_library': [
                'react', 'angular', 'vue', 'django', 'flask', 'spring',
                'express', 'fastapi', 'laravel', 'rails', 'asp.net',
                'tensorflow', 'pytorch', 'keras', 'scikit-learn', 'pandas',
                'numpy', 'jquery', 'bootstrap', 'tailwind'
            ],
            'database': [
                'mysql', 'postgresql', 'mongodb', 'redis', 'oracle',
                'sql server', 'sqlite', 'cassandra', 'dynamodb', 'firebase',
                'elasticsearch', 'mariadb'
            ],
            'cloud_devops': [
                'aws', 'azure', 'gcp', 'docker', 'kubernetes', 'jenkins',
                'gitlab', 'github actions', 'terraform', 'ansible',
                'circleci', 'travis ci', 'heroku', 'vercel', 'netlify'
            ],
            'tools_teknologi': [
                'git', 'linux', 'nginx', 'apache', 'rest api', 'graphql',
                'microservices', 'agile', 'scrum', 'jira', 'confluence',
                'slack', 'postman', 'swagger', 'webpack', 'babel'
            ],
            'data_science_ai': [
                'machine learning', 'deep learning', 'nlp', 'computer vision',
                'data analysis', 'data mining', 'big data', 'hadoop', 'spark',
                'tableau', 'power bi', 'statistical analysis'
            ],
            'soft_skills': [
                'leadership', 'communication', 'teamwork', 'problem solving',
                'project management', 'time management', 'critical thinking',
                'presentation', 'negotiation', 'analytical'
            ]
        }
        
        self.all_skills = []
        for skills in self.skill_database.values():
            self.all_skills.extend(skills)
    
    def ekstrak_keahlian(self, teks):
        """Ekstrak keahlian dari teks CV"""
        teks_lower = teks.lower()
        
        keahlian_ditemukan = {
            'semua': [],
            'berkategori': {}
        }
        
        for kategori, skills in self.skill_database.items():
            keahlian_kategori = []
            
            for skill in skills:
                pattern = r'\b' + re.escape(skill) + r'\b'
                matches = re.findall(pattern, teks_lower)
                
                if matches:
                    jumlah = len(matches)
                    keahlian_ditemukan['semua'].append({
                        'skill': skill,
                        'kategori': kategori,
                        'jumlah': jumlah,
                        'skor': jumlah * 10
                    })
                    keahlian_kategori.append(skill)
            
            if keahlian_kategori:
                keahlian_ditemukan['berkategori'][kategori] = keahlian_kategori
        
        keahlian_ditemukan['semua'] = sorted(
            keahlian_ditemukan['semua'],
            key=lambda x: x['skor'],
            reverse=True
        )
        
        return keahlian_ditemukan
    
    def hitung_level_keahlian(self, skill, teks):
        """Estimasi level keahlian"""
        teks_lower = teks.lower()
        
        level_keywords = {
            'expert': ['expert', 'senior', 'lead', 'architect', 'mastery', 'extensive'],
            'advanced': ['advanced', 'proficient', 'experienced', 'strong'],
            'intermediate': ['intermediate', 'moderate', 'working knowledge'],
            'beginner': ['beginner', 'basic', 'familiar', 'learning']
        }
        
        pattern = r'.{0,50}\b' + re.escape(skill) + r'\b.{0,50}'
        contexts = re.findall(pattern, teks_lower, re.IGNORECASE)
        
        level_scores = {level: 0 for level in level_keywords.keys()}
        
        for context in contexts:
            for level, keywords in level_keywords.items():
                for keyword in keywords:
                    if keyword in context:
                        level_scores[level] += 1
        
        if sum(level_scores.values()) == 0:
            return 'intermediate'
        
        return max(level_scores, key=level_scores.get)