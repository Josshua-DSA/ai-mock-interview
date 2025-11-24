"""
core/fungsi_utility.py
=======================
Module untuk fungsi-fungsi utility text mining (Enhanced dengan Indonesian NLP)
"""

import re
from collections import Counter, defaultdict
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


# ============================================================================
# INDONESIAN NLP PROCESSOR
# ============================================================================

class IndonesianNLPProcessor:
    """NLP Processor untuk Bahasa Indonesia"""
    
    def __init__(self):
        # Stopwords Bahasa Indonesia yang komprehensif
        self.stop_words = set([
            'yang', 'untuk', 'pada', 'ke', 'para', 'namun', 'menurut', 'antara', 'dia',
            'dua', 'ia', 'seperti', 'jika', 'sehingga', 'kembali', 'dan', 'tidak',
            'ini', 'karena', 'oleh', 'sebagai', 'dari', 'telah', 'bahwa', 'dengan',
            'di', 'tersebut', 'akan', 'tetapi', 'dalam', 'ada', 'adalah', 'atau', 'itu',
            'juga', 'saat', 'dapat', 'yaitu', 'kami', 'kita', 'anda', 'mereka', 'saya',
            'aku', 'nya', 'mu', 'ku', 'apa', 'siapa', 'dimana', 'kapan', 'mengapa', 'bagaimana',
            'sebuah', 'suatu', 'banyak', 'lebih', 'kurang', 'sangat', 'paling',
            'sekali', 'saja', 'sudah', 'belum', 'masih', 'sedang', 'bisa', 'harus', 'mungkin',
            'maka', 'lalu', 'kemudian', 'selain', 'terhadap', 'hingga', 'sampai', 'setelah',
            'sebelum', 'sambil', 'ketika', 'sejak', 'walau', 'walaupun', 'meskipun',
            'agar', 'supaya', 'bagi', 'tentang', 'tanpa', 'kecuali', 'selama', 'apabila',
            'seandainya', 'andaikan', 'biar', 'biarpun', 'kalau', 'asal', 'bahwasanya',
            'bahwasanapun', 'bahkan', 'malah', 'justru', 'lagi', 'lagi pula', 'lagipula', 
            'apalagi', 'terlebih', 'demi', 'guna', 'oleh karena itu', 'karena itu', 'jadi',
            'maka dari itu', 'sebab', 'lantaran', 'akibatnya', 'oleh sebab itu',
            'disebabkan oleh', 'berkat', 'bersama', 'serta', 'baik', 'ataupun', 'entah',
            'maupun', 'demikianlah'
        ])
        
        self.vectorizer = TfidfVectorizer(max_features=100)
    
    def preprocess_indonesian(self, text):
        """Preprocessing teks Bahasa Indonesia"""
        text = text.lower()
        # Hapus karakter khusus tapi pertahankan huruf Indonesia
        text = re.sub(r'[^a-zA-Z\s]', ' ', text)
        # Tokenisasi sederhana
        tokens = text.split()
        # Hapus stopwords dan kata yang terlalu pendek
        tokens = [word for word in tokens 
                 if word not in self.stop_words and len(word) > 2]
        return ' '.join(tokens)
    
    def extract_keywords_indonesian(self, text):
        """Ekstraksi keywords menggunakan frekuensi (Indonesian-aware)"""
        processed = self.preprocess_indonesian(text)
        tokens = processed.split()
        word_freq = defaultdict(int)
        for token in tokens:
            word_freq[token] += 1
        
        sorted_words = sorted(word_freq.items(), key=lambda x: x[1], reverse=True)
        return [word for word, freq in sorted_words[:10]]
    
    def calculate_similarity(self, answer, keywords):
        """Hitung similarity antara jawaban dan keywords"""
        processed_answer = self.preprocess_indonesian(answer)
        processed_keywords = ' '.join([self.preprocess_indonesian(kw) for kw in keywords])
        
        if not processed_answer or not processed_keywords:
            return 0.0
        
        try:
            vectors = self.vectorizer.fit_transform([processed_answer, processed_keywords])
            similarity = cosine_similarity(vectors[0:1], vectors[1:2])[0][0]
            return float(similarity)
        except:
            return 0.0
    
    def analyze_confidence(self, text):
        """Analisis confidence dari jawaban berdasarkan kata-kata Indonesia"""
        confidence_words = [
            'yakin', 'pasti', 'tentu', 'jelas', 'mampu', 'bisa', 'berhasil',
            'ahli', 'terampil', 'mahir', 'pengalaman', 'menguasai', 'profesional',
            'kompeten', 'sukses', 'efektif', 'efisien', 'optimal', 'terpercaya', 'handal',
            'berkualitas', 'unggul', 'terdepan', 'inovatif', 'kreatif', 'produktif',
            'berkontribusi', 'berprestasi', 'berdedikasi', 'disiplin', 'komitmen', 'fokus',
            'berorientasi', 'solutif', 'adaptif', 'kolaboratif', 'proaktif', 'responsif',
            'visioner', 'strategis', 'analitis', 'detail', 'teliti', 'terstruktur',
            'terorganisir', 'terencana', 'terukur', 'terarah', 'terfokus', 'terintegrasi',
            'terkini', 'terupdate', 'teruji', 'terbukti', 'terlatih', 'terdidik',
            'berpengalaman', 'berwawasan', 'berpengetahuan', 'berdaya', 'berenergi',
            'bersemangat', 'termotivasi'
        ]
        
        uncertainty_words = [
            'mungkin', 'barangkali', 'kira', 'sepertinya', 'agak', 'kurang',
            'ragu', 'belum', 'coba', 'mencoba', 'tidak yakin', 'masih belajar',
            'sedang mencoba', 'berusaha', 'berharap', 'semoga', 'akan mencoba',
            'usahakan', 'akan berusaha', 'berupaya', 'berikhtiar', 'cobalah',
            'mungkin saja', 'bisa jadi', 'entahlah', 'siapa tahu', 'tidak pasti',
            'ragu-ragu', 'bingung', 'galau', 'takut', 'cemas', 'khawatir', 'gelisah',
            'was', 'bimbang', 'tak pasti', 'tak yakin'
        ]
        
        text_lower = text.lower()
        confidence_score = sum(1 for word in confidence_words if word in text_lower)
        uncertainty_score = sum(1 for word in uncertainty_words if word in text_lower)
        
        total = confidence_score + uncertainty_score
        if total == 0:
            return 0.5  # Neutral
        
        return confidence_score / total
    
    def calculate_length_quality(self, text, optimal_min=30, optimal_max=200):
        """Evaluasi kualitas panjang jawaban"""
        word_count = len(text.split())
        
        if word_count < optimal_min * 0.5:
            return 0.3  # Terlalu pendek
        elif word_count < optimal_min:
            return 0.6
        elif optimal_min <= word_count <= optimal_max:
            return 1.0  # Optimal
        elif word_count <= optimal_max * 1.5:
            return 0.8
        else:
            return 0.6  # Terlalu panjang


# ============================================================================
# GLOBAL NLP PROCESSOR INSTANCE
# ============================================================================

# Singleton instance untuk digunakan di seluruh aplikasi
_indonesian_nlp = None

def get_indonesian_nlp():
    """Get or create Indonesian NLP processor instance"""
    global _indonesian_nlp
    if _indonesian_nlp is None:
        _indonesian_nlp = IndonesianNLPProcessor()
    return _indonesian_nlp


# ============================================================================
# EXISTING FUNCTIONS (Enhanced dengan Indonesian support)
# ============================================================================

def preprocess_text(text, use_indonesian=False):
    """
    Preprocessing teks untuk analisis
    
    Args:
        text (str): Teks mentah
        use_indonesian (bool): Gunakan Indonesian NLP processor
        
    Returns:
        str: Teks yang sudah diproses
    """
    if use_indonesian:
        nlp = get_indonesian_nlp()
        return nlp.preprocess_indonesian(text)
    
    # Original preprocessing (English)
    text = text.lower()
    text = re.sub(r'http\S+|www\S+|https\S+', '', text, flags=re.MULTILINE)
    text = re.sub(r'\S+@\S+', '', text)
    text = re.sub(r'\s+', ' ', text)
    return text.strip()


def ekstrak_keywords(text, top_n=20, use_indonesian=True):
    """
    Ekstrak keywords penting dari teks (Enhanced dengan Indonesian support)
    
    Args:
        text (str): Teks untuk diekstrak
        top_n (int): Jumlah top keywords
        use_indonesian (bool): Gunakan Indonesian NLP
        
    Returns:
        dict: Keywords yang diekstrak
    """
    if use_indonesian:
        nlp = get_indonesian_nlp()
        indonesian_keywords = nlp.extract_keywords_indonesian(text)
        
        # Gabungkan dengan analisis standar
        text_clean = text.lower()
        text_clean = re.sub(r'[^\w\s]', ' ', text_clean)
        words = text_clean.split()
        
        # Combine stopwords (English + Indonesian)
        stop_words = {
            'the', 'a', 'an', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for',
            'of', 'with', 'by', 'from', 'as', 'is', 'was', 'are', 'were', 'been',
            'be', 'have', 'has', 'had', 'do', 'does', 'did', 'will', 'would',
            'should', 'could', 'may', 'might', 'must', 'can'
        }
        stop_words.update(nlp.stop_words)
        
        filtered_words = [w for w in words if w not in stop_words and len(w) > 2]
        word_freq = Counter(filtered_words)
        top_keywords = [word for word, count in word_freq.most_common(top_n)]
        
        # Combine results
        combined_keywords = list(set(indonesian_keywords + top_keywords[:10]))
        
    else:
        # Original implementation
        text_clean = text.lower()
        text_clean = re.sub(r'[^\w\s]', ' ', text_clean)
        words = text_clean.split()
        
        stop_words = {
            'the', 'a', 'an', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for',
            'of', 'with', 'by', 'from', 'as', 'is', 'was', 'are', 'were', 'been',
            'be', 'have', 'has', 'had', 'do', 'does', 'did', 'will', 'would',
            'should', 'could', 'may', 'might', 'must', 'can'
        }
        
        filtered_words = [w for w in words if w not in stop_words and len(w) > 3]
        word_freq = Counter(filtered_words)
        combined_keywords = [word for word, count in word_freq.most_common(top_n)]
    
    technical_terms = filter_technical_terms(combined_keywords)
    action_verbs = filter_action_verbs(combined_keywords)
    
    return {
        'top_keywords': combined_keywords[:top_n],
        'technical_terms': technical_terms,
        'action_verbs': action_verbs
    }


def filter_technical_terms(keywords):
    """Filter keywords teknis (bilingual)"""
    technical_indicators = [
        # English
        'data', 'system', 'software', 'development', 'design', 'analysis',
        'implementation', 'project', 'management', 'application', 'database',
        # Indonesian
        'sistem', 'pengembangan', 'implementasi', 'proyek', 'manajemen',
        'aplikasi', 'analisis', 'desain', 'teknologi'
    ]
    
    technical_terms = []
    for keyword in keywords:
        if any(indicator in keyword for indicator in technical_indicators):
            technical_terms.append(keyword)
    
    return technical_terms[:15]


def filter_action_verbs(keywords):
    """Filter action verbs (bilingual)"""
    action_verbs_list = [
        # English
        'develop', 'design', 'implement', 'manage', 'lead', 'create',
        'build', 'analyze', 'optimize', 'improve', 'maintain',
        # Indonesian
        'mengembangkan', 'merancang', 'mengimplementasi', 'mengelola',
        'memimpin', 'membuat', 'menganalisis', 'mengoptimasi',
        'meningkatkan', 'memelihara'
    ]
    
    found_verbs = []
    for keyword in keywords:
        if any(verb in keyword for verb in action_verbs_list):
            found_verbs.append(keyword)
    
    return found_verbs[:15]


def extract_contact_info(text):
    """Ekstrak informasi kontak dari CV"""
    contact_info = {
        'email': None,
        'phone': None,
        'linkedin': None
    }
    
    # Email
    email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
    emails = re.findall(email_pattern, text)
    if emails:
        contact_info['email'] = emails[0]
    
    # Phone
    phone_patterns = [
        r'\+?[\d\s\-\(\)]{10,}',
        r'\d{3}[-\.\s]?\d{3}[-\.\s]?\d{4}'
    ]
    for pattern in phone_patterns:
        phones = re.findall(pattern, text)
        if phones:
            contact_info['phone'] = phones[0]
            break
    
    # LinkedIn
    linkedin_pattern = r'linkedin\.com/in/[\w\-]+'
    linkedins = re.findall(linkedin_pattern, text, re.IGNORECASE)
    if linkedins:
        contact_info['linkedin'] = linkedins[0]
    
    return contact_info


def normalize_skill_name(skill):
    """Normalisasi nama keahlian"""
    skill_mapping = {
        'js': 'javascript', 'ts': 'typescript', 'py': 'python',
        'react.js': 'react', 'node.js': 'node', 'vue.js': 'vue'
    }
    skill_lower = skill.lower().strip()
    return skill_mapping.get(skill_lower, skill_lower)


# ============================================================================
# NEW INDONESIAN-SPECIFIC FUNCTIONS
# ============================================================================

def analyze_answer_confidence(text):
    """
    Analisis confidence level dari jawaban (Indonesian-aware)
    
    Args:
        text (str): Teks jawaban
        
    Returns:
        float: Confidence score (0-1)
    """
    nlp = get_indonesian_nlp()
    return nlp.analyze_confidence(text)


def calculate_similarity_indonesian(answer, keywords):
    """
    Hitung similarity antara jawaban dan keywords (Indonesian-aware)
    
    Args:
        answer (str): Teks jawaban
        keywords (list): List kata kunci
        
    Returns:
        float: Similarity score (0-1)
    """
    nlp = get_indonesian_nlp()
    return nlp.calculate_similarity(answer, keywords)


def evaluate_response_length(text, optimal_min=30, optimal_max=200):
    """
    Evaluasi kualitas panjang jawaban
    
    Args:
        text (str): Teks jawaban
        optimal_min (int): Minimum optimal word count
        optimal_max (int): Maximum optimal word count
        
    Returns:
        float: Quality score (0-1)
    """
    nlp = get_indonesian_nlp()
    return nlp.calculate_length_quality(text, optimal_min, optimal_max)