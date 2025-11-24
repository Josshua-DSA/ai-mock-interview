"""
core/analisis_kualitas.py
==========================
Module untuk analisis kualitas jawaban interview (Enhanced dengan Competency Matrix)
"""

import re
from .competency import CompetencyMatrix, ScoringRubric
from .fungsi_utility import (  # ← UPDATE INI
    analyze_answer_confidence,
    calculate_similarity_indonesian,
    evaluate_response_length
)

class AnswerQualityAnalyzer:
    """Class untuk menganalisis kualitas jawaban interview (Enhanced)"""
    
    def __init__(self, position='software_engineer'):
        """
        Inisialisasi analyzer
        
        Args:
            position (str): Posisi pekerjaan untuk competency matrix
        """
        self.filler_words = [
            'um', 'uh', 'like', 'you know', 'basically', 'actually',
            'literally', 'sort of', 'kind of', 'i mean', 'well',
            'em', 'eh', 'gitu', 'kan', 'sih', 'ya'
        ]
        
        # Initialize competency components
        self.competency_matrix = CompetencyMatrix()
        self.scoring_rubric = ScoringRubric()
        self.position = position

        # BARU! Bank kata teknis per posisi
        self._init_technical_keywords()
        
        # BARU! Transition words yang lebih lengkap
        self._init_coherence_indicators()

    def _init_technical_keywords(self):
        """Initialize bank kata teknis per posisi"""
        self.technical_keywords_by_position = {
            'software_engineer': [
                # Programming & Development
                'code', 'coding', 'program', 'programming', 'develop', 'development',
                'implement', 'implementation', 'build', 'create', 'design',
                # Languages
                'python', 'java', 'javascript', 'typescript', 'php', 'ruby', 'go',
                'c++', 'c#', 'sql', 'html', 'css',
                # Concepts
                'algorithm', 'data structure', 'api', 'rest', 'graphql',
                'database', 'backend', 'frontend', 'fullstack',
                'oop', 'object oriented', 'functional',
                # Tools & Frameworks
                'react', 'angular', 'vue', 'django', 'flask', 'spring',
                'node', 'express', 'git', 'docker', 'kubernetes',
                # Practices
                'testing', 'debug', 'optimize', 'refactor', 'deploy',
                'ci cd', 'agile', 'scrum', 'microservices',
                # Indonesian
                'kode', 'pemrograman', 'mengembangkan', 'implementasi',
                'algoritma', 'basis data', 'pengujian'
            ],
            'marketing_manager': [
                # Strategy & Planning
                'strategy', 'strategi', 'campaign', 'kampanye', 'planning',
                'perencanaan', 'target', 'goal', 'objective', 'kpi',
                # Marketing Specific
                'branding', 'brand', 'marketing', 'digital marketing',
                'social media', 'content', 'konten', 'seo', 'sem',
                'engagement', 'awareness', 'reach', 'impression',
                # Analysis & Metrics
                'roi', 'analytics', 'metrics', 'conversion', 'funnel',
                'customer', 'audience', 'segment', 'targeting',
                # Creative
                'creative', 'kreatif', 'design', 'visual', 'copywriting',
                'storytelling', 'narrative',
                # Management
                'manage', 'lead', 'coordinate', 'budget', 'timeline',
                'mengelola', 'memimpin', 'koordinasi'
            ],
            'data_analyst': [
                # Data & Analysis
                'data', 'analysis', 'analisis', 'analyze', 'menganalisis',
                'dataset', 'database', 'query', 'sql',
                # Tools
                'excel', 'python', 'pandas', 'numpy', 'tableau',
                'powerbi', 'power bi', 'visualization', 'visualisasi',
                # Statistics
                'statistics', 'statistik', 'correlation', 'regression',
                'trend', 'pattern', 'insight', 'finding',
                # Process
                'clean', 'transform', 'aggregate', 'join', 'filter',
                'pivot', 'dashboard', 'report', 'metric',
                # Business
                'kpi', 'performance', 'business intelligence', 'bi',
                'stakeholder', 'recommendation', 'rekomendasi'
            ],
            'data_scientist': [
                # ML & AI
                'machine learning', 'deep learning', 'model', 'algorithm',
                'neural network', 'classification', 'regression', 'clustering',
                # Tools & Frameworks
                'python', 'tensorflow', 'pytorch', 'scikit-learn', 'keras',
                'pandas', 'numpy', 'jupyter',
                # Process
                'training', 'validation', 'testing', 'feature engineering',
                'hyperparameter', 'overfitting', 'accuracy', 'precision',
                # Advanced
                'nlp', 'computer vision', 'reinforcement learning',
                'ensemble', 'gradient boosting', 'random forest'
            ],
            'data_engineer': [
                # Infrastructure
                'pipeline', 'etl', 'data pipeline', 'workflow', 'airflow',
                'spark', 'hadoop', 'kafka', 'streaming',
                # Database
                'database', 'sql', 'nosql', 'postgresql', 'mongodb',
                'redis', 'elasticsearch', 'data warehouse', 'data lake',
                # Cloud & DevOps
                'aws', 'azure', 'gcp', 'cloud', 's3', 'lambda',
                'docker', 'kubernetes', 'terraform',
                # Engineering
                'schema', 'optimization', 'scalability', 'distributed',
                'batch processing', 'real-time', 'monitoring'
            ],
            'customer_service': [
                # Customer Interaction
                'customer', 'pelanggan', 'client', 'service', 'layanan',
                'support', 'help', 'assist', 'membantu',
                # Problem Solving
                'solve', 'solution', 'solusi', 'resolve', 'menyelesaikan',
                'complaint', 'keluhan', 'issue', 'problem', 'masalah',
                # Communication
                'communicate', 'berkomunikasi', 'listen', 'mendengarkan',
                'explain', 'menjelaskan', 'empathy', 'empati',
                # Quality
                'satisfaction', 'kepuasan', 'quality', 'kualitas',
                'feedback', 'responsive', 'responsif', 'professional',
                # Skills
                'patient', 'sabar', 'friendly', 'ramah', 'polite', 'sopan'
            ]
        }

    def _init_coherence_indicators(self):
        """Initialize indicator koherensi yang lebih lengkap"""
        self.transition_words = [
            # English - Sequential
            'first', 'second', 'third', 'finally', 'lastly',
            'then', 'next', 'after', 'before', 'during',
            # English - Additive
            'also', 'furthermore', 'moreover', 'additionally',
            'in addition', 'besides', 'as well as',
            # English - Contrast
            'however', 'but', 'although', 'nevertheless',
            'on the other hand', 'in contrast', 'whereas',
            # English - Cause/Effect
            'therefore', 'thus', 'consequently', 'as a result',
            'because', 'since', 'due to', 'for this reason',
            # English - Example
            'for example', 'for instance', 'such as', 'namely',
            'specifically', 'to illustrate',
            # Indonesian - Sequential
            'pertama', 'kedua', 'ketiga', 'akhirnya', 'terakhir',
            'kemudian', 'lalu', 'selanjutnya', 'setelah', 'sebelum',
            # Indonesian - Additive
            'juga', 'selain itu', 'tambahan', 'serta', 'dan juga',
            # Indonesian - Contrast
            'namun', 'tetapi', 'meskipun', 'walaupun', 'sebaliknya',
            'di sisi lain',
            # Indonesian - Cause/Effect
            'oleh karena itu', 'karena itu', 'sebab', 'akibatnya',
            'sehingga', 'maka', 'jadi',
            # Indonesian - Example
            'misalnya', 'contohnya', 'seperti', 'sebagai contoh'
        ]
        
        self.structure_markers = [
            'first', 'second', 'third', 'finally',
            'pertama', 'kedua', 'ketiga', 'akhirnya',
            'step', 'langkah', 'point', 'poin'
        ]
    
    def analisis_jawaban(self, jawaban, expected_keywords=None, position=None):
        """
        Analisis kualitas jawaban interview (Enhanced)
        
        Args:
            jawaban (str): Teks jawaban
            expected_keywords (list): Kata kunci yang diharapkan
            position (str): Posisi pekerjaan (opsional, override init)
            
        Returns:
            dict: Analisis lengkap dengan competency scoring
        """
        if not jawaban or len(jawaban.strip()) < 10:
            return self._hasil_default()
        
        # Gunakan position dari parameter atau dari init
        current_position = position or self.position
        
        # === ANALISIS STANDAR ===
        hasil = {
            'length_score': self._skor_panjang(jawaban),
            'clarity_score': self._skor_kejelasan(jawaban),
            'technical_depth': self._skor_kedalaman_teknis(jawaban),  # ← NOW DYNAMIC!
            'coherence_score': self._skor_koherensi(jawaban),        # ← NOW DYNAMIC!
            'keyword_coverage': self._skor_kata_kunci(jawaban, expected_keywords),
            'verbosity_score': self._skor_verbositas(jawaban),
            'sentiment_score': self._skor_sentimen(jawaban)
        }
        
        # === ANALISIS COMPETENCY (BARU!) ===
        competency_scores = self.competency_matrix.calculate_competency_score(
            jawaban, 
            current_position
        )
        
        # Ambil overall competency score
        competency_score = competency_scores.get('overall_competency_score', 60)
        
        # === HITUNG OVERALL QUALITY (Enhanced Formula) ===
        # Bobot yang lebih seimbang antara analisis standar dan competency
        hasil['overall_quality'] = (
            hasil['length_score'] * 0.10 +          # 10% - Panjang
            hasil['clarity_score'] * 0.15 +         # 15% - Kejelasan
            hasil['technical_depth'] * 0.15 +       # 15% - Kedalaman teknis
            hasil['coherence_score'] * 0.15 +       # 15% - Koherensi
            hasil['keyword_coverage'] * 0.10 +      # 10% - Kata kunci
            hasil['verbosity_score'] * 0.05 +       # 5%  - Verbositas
            competency_score * 0.30                 # 30% - Competency (BARU!)
        )
        
        # Tambahkan competency details
        hasil['competency_analysis'] = competency_scores
        hasil['position_analyzed'] = current_position
        
        # === RUBRIC ASSESSMENT ===
        hasil['rubric_assessment'] = {
            'kualitas_konten': self.scoring_rubric.get_level_from_score(
                hasil['overall_quality'], 'kualitas_konten'
            ),
            'kelengkapan': self.scoring_rubric.get_level_from_score(
                hasil['length_score'], 'kelengkapan'
            ),
            'kejelasan': self.scoring_rubric.get_level_from_score(
                hasil['clarity_score'], 'kejelasan'
            ),
            'relevansi': self.scoring_rubric.get_level_from_score(
                hasil['keyword_coverage'], 'relevansi'
            ),
            'kedalaman': self.scoring_rubric.get_level_from_score(
                hasil['technical_depth'], 'kedalaman'
            )
        }
        
        # Overall assessment
        hasil['overall_assessment'] = self.scoring_rubric.get_overall_assessment(
            hasil['overall_quality']
        )
        
        return hasil
    
    def _hasil_default(self):
        """Return hasil default untuk jawaban kosong"""
        return {
            'length_score': 0,
            'clarity_score': 0,
            'technical_depth': 0,
            'coherence_score': 0,
            'keyword_coverage': 0,
            'verbosity_score': 0,
            'sentiment_score': 0,
            'overall_quality': 0,
            'competency_analysis': {},
            'rubric_assessment': {},
            'overall_assessment': {
                'score': 0,
                'level': 'kurang',
                'description': 'Jawaban tidak valid atau terlalu pendek',
                'feedback': ['Silakan berikan jawaban yang lebih lengkap'],
                'color': 'red'
            }
        }
    
    def _skor_panjang(self, jawaban):
        """Skor berdasarkan panjang (lebih adil)"""
        jumlah_kata = len(jawaban.split())
        
        # Formula yang lebih smooth dan fair
        if jumlah_kata < 30:
            return (jumlah_kata / 30) * 40  # 0-40 untuk sangat pendek
        elif jumlah_kata < 50:
            return 40 + ((jumlah_kata - 30) / 20) * 20  # 40-60
        elif jumlah_kata <= 200:
            return 60 + ((jumlah_kata - 50) / 150) * 40  # 60-100 (optimal zone)
        elif jumlah_kata <= 300:
            return 100 - ((jumlah_kata - 200) / 100) * 15  # 100-85 (masih OK)
        else:
            return max(70, 85 - ((jumlah_kata - 300) / 100) * 5)  # Decline gradually
    
    def _skor_kejelasan(self, jawaban):
        """Skor kejelasan (enhanced)"""
        kalimat = re.split(r'[.!?]+', jawaban)
        kalimat = [k.strip() for k in kalimat if k.strip()]
        
        if not kalimat:
            return 0
        
        # Rata-rata panjang kalimat (optimal: 12-30 kata)
        rata_panjang = sum(len(k.split()) for k in kalimat) / len(kalimat)
        
        # Scoring yang lebih adil
        if 12 <= rata_panjang <= 30:
            skor_panjang = 100
        elif rata_panjang < 12:
            skor_panjang = max(60, (rata_panjang / 12) * 100)  # Minimal 60
        else:
            skor_panjang = max(70, 100 - (rata_panjang - 30) * 2)  # Decline slower
        
        # Cek penggunaan filler words (penalty lebih kecil)
        teks_lower = jawaban.lower()
        filler_count = sum(teks_lower.count(word) for word in self.filler_words)
        filler_penalty = min(filler_count * 3, 20)  # Max penalty 20% (lebih adil)

        confidence = analyze_answer_confidence(jawaban)
        if confidence > 0.7:
            skor_panjang = min(100, skor_panjang * 1.05)  # 5% boost
        elif confidence < 0.3:
            skor_panjang = skor_panjang * 0.95  # 5% penalty
    
        return max(0, skor_panjang - filler_penalty)
    
    def _skor_kedalaman_teknis(self, jawaban):
        """
        Skor kedalaman teknis (FIXED - Dynamic per position)
        """
        teks_lower = jawaban.lower()
        
        # Get position-specific keywords
        position_key = self.position.lower().replace(' ', '_')
        technical_indicators = self.technical_keywords_by_position.get(
            position_key,
            self.technical_keywords_by_position['software_engineer']
        )
        
        # Hitung matches
        exact_matches = sum(1 for word in technical_indicators if word in teks_lower)
        
        # Partial matches untuk kata compound
        partial_matches = 0
        for word in technical_indicators:
            if ' ' not in word:  # Single word
                # Check if root word appears
                word_root = word[:4] if len(word) > 4 else word
                if word_root in teks_lower and word not in teks_lower:
                    partial_matches += 0.5
        
        total_matches = exact_matches + partial_matches
        jumlah_kata = len(jawaban.split())
        
        if jumlah_kata == 0:
            return 0
        
        # Hitung density
        technical_density = (total_matches / jumlah_kata) * 100
        
        # Scoring dengan threshold yang lebih realistis
        if total_matches == 0:
            return 40  # Base score
        elif total_matches >= 10:  # Banyak technical terms
            return min(100, 75 + (total_matches - 10) * 2)
        elif total_matches >= 5:  # Cukup banyak
            return 60 + (total_matches - 5) * 3
        elif total_matches >= 2:  # Beberapa
            return 50 + (total_matches - 2) * 3
        else:  # Sedikit
            return 40 + (total_matches * 5)
    
    def _skor_koherensi(self, jawaban):
        """
        Skor koherensi (FIXED - More comprehensive)
        """
        kalimat = re.split(r'[.!?]+', jawaban)
        kalimat = [k.strip() for k in kalimat if k.strip()]
        
        if len(kalimat) < 2:
            return 55  # Base score untuk jawaban pendek
        
        teks_lower = jawaban.lower()
        
        # 1. Transition words (35 points)
        transition_count = sum(1 for word in self.transition_words if word in teks_lower)
        transition_score = min(35, transition_count * 7)
        
        # 2. Structure markers (25 points)
        structure_count = sum(1 for marker in self.structure_markers if marker in teks_lower)
        structure_score = min(25, structure_count * 12)
        
        # 3. Paragraph coherence (20 points)
        # Check for logical flow
        has_intro = any(word in teks_lower[:100] for word in ['saya', 'pengalaman', 'i have', 'my experience'])
        has_body = len(kalimat) >= 3
        has_conclusion = any(word in teks_lower[-100:] for word in ['sehingga', 'oleh karena', 'therefore', 'jadi', 'thus'])
        
        coherence_bonus = 0
        if has_intro:
            coherence_bonus += 7
        if has_body:
            coherence_bonus += 7
        if has_conclusion:
            coherence_bonus += 6
        
        # 4. Sentence length consistency (20 points)
        avg_sentence_length = sum(len(k.split()) for k in kalimat) / len(kalimat)
        if 10 <= avg_sentence_length <= 25:
            length_consistency = 20
        elif 5 <= avg_sentence_length < 10 or 25 < avg_sentence_length <= 35:
            length_consistency = 15
        else:
            length_consistency = 10
        
        # Total score
        total_score = transition_score + structure_score + coherence_bonus + length_consistency
        
        # Bonus untuk jawaban yang sangat koheren
        if transition_count >= 3 and structure_count >= 1:
            total_score = min(100, total_score + 5)
        
        return min(100, total_score)
    
    def _skor_kata_kunci(self, jawaban, expected_keywords):
        """Skor kata kunci (enhanced)"""
        if not expected_keywords:
            return 70  # Neutral score lebih tinggi
        
        teks_lower = jawaban.lower()

        # Indonesian similarity
        indo_similarity = calculate_similarity_indonesian(jawaban, expected_keywords)
        
        # Exact matches
        teks_lower = jawaban.lower()
        exact_matches = sum(1 for kw in expected_keywords if kw.lower() in teks_lower)
        
        # Partial matches
        partial_matches = 0
        for kw in expected_keywords:
            kw_lower = kw.lower()
            # Cek partial match (misal "python" cocok dengan "pythonic")
            if any(kw_lower in word for word in teks_lower.split()):
                partial_matches += 0.5
        
        total_matches = exact_matches + partial_matches
        coverage_ratio = total_matches / len(expected_keywords)
        
        # COMBINE scores
        match_score = 50 + (coverage_ratio * 40)  # Max 90 from matches
        similarity_score = indo_similarity * 100  # Max 100 from similarity
        
        # Weighted average
        final_score = (match_score * 0.6) + (similarity_score * 0.4)

        return min(100, final_score)
        

    
    def _skor_verbositas(self, jawaban):
        """Skor verbositas (enhanced)"""
        kata_unik = set(jawaban.lower().split())
        total_kata = len(jawaban.split())
        
        if total_kata == 0:
            return 0
        
        uniqueness_ratio = len(kata_unik) / total_kata
        
        # Optimal range lebih luas: 0.55-0.85
        if 0.55 <= uniqueness_ratio <= 0.85:
            return 100
        elif uniqueness_ratio < 0.55:
            return max(60, (uniqueness_ratio / 0.55) * 100)  # Minimal 60
        else:
            return max(70, 100 - (uniqueness_ratio - 0.85) * 150)
    
    def _skor_sentimen(self, jawaban):
        """Skor sentimen (enhanced)"""
        teks_lower = jawaban.lower()
        
        positive_words = [
            'success', 'achieve', 'improve', 'excellent', 'great', 'effective',
            'efficient', 'optimize', 'enhance', 'benefit', 'advantage',
            'sukses', 'berhasil', 'meningkatkan', 'bagus', 'efektif', 'efisien',
            'positif', 'baik', 'mantap', 'optimal', 'semangat', 'unggul', 'hebat',
            'terbaik', 'luar biasa', 'menakjubkan', 'menguntungkan', 'keuntungan',
            'yakin', 'pasti', 'tentu', 'jelas', 'mampu', 'bisa', 'berhasil',
            'ahli', 'terampil', 'mahir', 'pengalaman', 'menguasai', 'profesional',
            'kompeten', 'sukses', 'efektif', 'efisien', 'optimal', 'terpercaya', 'handal',
            'berkualitas', 'unggul', 'terdepan', 'inovatif', 'kreatif', 'produktif', 'berkontribusi',
            'berprestasi', 'berdedikasi', 'disiplin', 'komitmen', 'fokus', 'berorientasi',
            'solutif', 'adaptif', 'kolaboratif', 'proaktif', 'responsif', 'visioner',
            'strategis', 'analitis', 'detail', 'teliti', 'terstruktur', 'terorganisir',
            'terencana', 'terukur', 'terarah', 'terfokus', 'terintegrasi',
            'terkini', 'terupdate', 'terpercaya', 'teruji', 'terbukti', 'terampil',
            'terlatih', 'terdidik', 'berpengalaman', 'berwawasan', 'berpengetahuan',
            'berkualitas', 'berdaya', 'berenergi', 'bersemangat', 'termotivasi'
        ]
        
        negative_words = [
            'fail', 'problem', 'difficult', 'challenge', 'issue', 'bad',
            'poor', 'weak', 'unable', 'cannot', 'gagal', 'masalah', 'sulit',
            'buruk', 'lemah', 'tidak bisa','mungkin', 'barangkali', 'kira', 'sepertinya', 'agak', 'kurang',
            'ragu', 'belum', 'coba', 'mencoba', 'tidak yakin', 'masih belajar',
            'sedang mencoba', 'berusaha', 'berharap', 'semoga', 'akan mencoba',
            'usahakan', 'usahakanlah', 'akan berusaha', 'berupaya', 'berikhtiar',
            'cobalah', 'mungkin saja', 'bisa jadi', 'entahlah', 'siapa tahu',
            'tidak pasti', 'tidak yakin', 'ragu-ragu', 'bingung', 'galau', 'takut',
            'cemas', 'khawatir', 'gelisah', 'was', 'bingung', 'bimbang', 'tak pasti',
            'tak yakin', 'takut', 'ragu', 'bimbang', 'gelisah', 'cemas', 'khawatir'
        ]
        
        positive_count = sum(1 for word in positive_words if word in teks_lower)
        negative_count = sum(1 for word in negative_words if word in teks_lower)
        
        total = positive_count + negative_count
        if total == 0:
            return 0  # Neutral
        
        # Sentiment score -1 to 1
        return (positive_count - negative_count) / total
    
    def set_position(self, position):
        """Update posisi untuk competency analysis"""
        self.position = position
    
    def get_detailed_feedback(self, hasil_analisis):
        """
        Generate feedback detail berdasarkan hasil analisis
        
        Args:
            hasil_analisis (dict): Hasil dari analisis_jawaban()
            
        Returns:
            list: List feedback spesifik
        """
        feedback = []
        
        # Feedback berdasarkan overall quality
        overall = hasil_analisis['overall_quality']
        if overall >= 85:
            feedback.append("✅ Performa sangat baik! Jawaban Anda komprehensif dan profesional.")
        elif overall >= 70:
            feedback.append("👍 Performa baik. Beberapa area bisa diperbaiki untuk hasil optimal.")
        elif overall >= 55:
            feedback.append("📝 Performa cukup. Fokus pada detail dan kedalaman jawaban.")
        else:
            feedback.append("⚠️ Perlu peningkatan signifikan. Latihan lebih intensif diperlukan.")
        
        # Feedback spesifik per aspek
        if hasil_analisis['length_score'] < 60:
            feedback.append("📏 Jawaban terlalu singkat. Tambahkan lebih banyak detail dan contoh.")
        
        if hasil_analisis['clarity_score'] < 60:
            feedback.append("🔍 Tingkatkan kejelasan. Gunakan struktur kalimat yang lebih jelas.")
        
        if hasil_analisis['technical_depth'] < 60:
            feedback.append("🔧 Tambahkan lebih banyak detail teknis dan istilah yang relevan.")
        
        if hasil_analisis['coherence_score'] < 60:
            feedback.append("🔗 Gunakan lebih banyak transition words untuk koherensi yang lebih baik.")
        
        if hasil_analisis['keyword_coverage'] < 60:
            feedback.append("🎯 Sertakan lebih banyak kata kunci yang relevan dengan pertanyaan.")
        
        # Competency feedback
        if 'competency_analysis' in hasil_analisis:
            comp_score = hasil_analisis['competency_analysis'].get('overall_competency_score', 0)
            if comp_score < 60:
                feedback.append("💼 Tunjukkan lebih banyak kompetensi yang relevan dengan posisi ini.")
        
        return feedback