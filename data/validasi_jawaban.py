from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import re
from collections import defaultdict

class IndonesianNLPProcessor:
    """NLP Processor untuk Bahasa Indonesia"""
    
    def __init__(self):
        # Stopwords Bahasa Indonesia yang komprehensif
        self.stop_words = set([
            'yang', 'untuk', 'pada', 'ke', 'para', 'namun', 'menurut', 'antara', 'dia',
            'dua', 'ia', 'seperti', 'jika', 'jika', 'sehingga', 'kembali', 'dan', 'tidak',
            'ini', 'karena', 'oleh', 'sebagai', 'dari', 'telah', 'bahwa', 'untuk', 'dengan',
            'di', 'tersebut', 'akan', 'tetapi', 'dalam', 'ada', 'adalah', 'atau', 'itu',
            'juga', 'saat', 'dapat', 'yaitu', 'kami', 'kita', 'anda', 'mereka', 'saya',
            'aku', 'nya', 'mu', 'ku', 'apa', 'siapa', 'dimana', 'kapan', 'mengapa', 'bagaimana',
            'sebuah', 'suatu', 'para', 'banyak', 'lebih', 'kurang', 'sangat', 'paling',
            'sekali', 'saja', 'sudah', 'belum', 'masih', 'sedang', 'bisa', 'harus', 'mungkin',
            'maka', 'lalu', 'kemudian', 'selain', 'terhadap', 'hingga', 'sampai', 'setelah',
            'sebelum', 'sambil', 'ketika', 'sejak', 'walau', 'walaupun', 'meskipun',
            'agar', 'supaya', 'bagi', 'tentang', 'tanpa', 'kecuali', 'selama', 'apabila',
            'seandainya', 'andaikan', 'biar', 'biarpun', 'kalau', 'asal', 'bahwasanya',
            'bahwasanapun', 'bahkan', 'malah', 'justru', 'lagi', 'lagi pula', 'lagipula', 'apalagi', 'terlebih',
            'demi', 'guna', 'guna untuk', 'guna demi', 'sehingga', 'supaya', 'untuk supaya', 'untuk agar', 'dengan demikian',
            'oleh karena itu', 'karena itu', 'jadi', 'maka dari itu', 'sebab', 'lantaran', 'sebabnya', 'karena sebab', 'akibatnya',
            'oleh sebab itu', 'disebabkan oleh', 'berkat', 'berkat karena', 'dengan', 'bersama', 'serta', 'juga', 'dan juga', 
            'baik', 'ataupun', 'entah', 'entah...entah', 'atau...atau', 'baik...maupun', 'maupun', 'sebab itu', 'demikianlah'
        ])
        
        self.vectorizer = TfidfVectorizer(max_features=100)
    
    def preprocess_text(self, text):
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
    
    def extract_keywords(self, text):
        """Ekstraksi keywords menggunakan frekuensi"""
        processed = self.preprocess_text(text)
        tokens = processed.split()
        word_freq = defaultdict(int)
        for token in tokens:
            word_freq[token] += 1
        
        sorted_words = sorted(word_freq.items(), key=lambda x: x[1], reverse=True)
        return [word for word, freq in sorted_words[:10]]
    
    def calculate_similarity(self, answer, keywords):
        """Hitung similarity antara jawaban dan keywords kompetensi"""
        processed_answer = self.preprocess_text(answer)
        processed_keywords = ' '.join([self.preprocess_text(kw) for kw in keywords])
        
        if not processed_answer or not processed_keywords:
            return 0.0
        
        try:
            vectors = self.vectorizer.fit_transform([processed_answer, processed_keywords])
            similarity = cosine_similarity(vectors[0:1], vectors[1:2])[0][0]
            return similarity
        except:
            return 0.0
    
    def analyze_sentiment_confidence(self, text):
        """Analisis confidence dari jawaban berdasarkan kata-kata Indonesia"""
        confidence_words = [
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
        uncertainty_words = [
            'mungkin', 'barangkali', 'kira', 'sepertinya', 'agak', 'kurang',
            'ragu', 'belum', 'coba', 'mencoba', 'tidak yakin', 'masih belajar',
            'sedang mencoba', 'berusaha', 'berharap', 'semoga', 'akan mencoba',
            'usahakan', 'usahakanlah', 'akan berusaha', 'berupaya', 'berikhtiar',
            'cobalah', 'mungkin saja', 'bisa jadi', 'entahlah', 'siapa tahu',
            'tidak pasti', 'tidak yakin', 'ragu-ragu', 'bingung', 'galau', 'takut',
            'cemas', 'khawatir', 'gelisah', 'was', 'bingung', 'bimbang', 'tak pasti',
            'tak yakin', 'takut', 'ragu', 'bimbang', 'gelisah', 'cemas', 'khawatir'
        ]
        
        text_lower = text.lower()
        confidence_score = sum(1 for word in confidence_words if word in text_lower)
        uncertainty_score = sum(1 for word in uncertainty_words if word in text_lower)
        
        total = confidence_score + uncertainty_score
        if total == 0:
            return 0.5
        
        return confidence_score / total
    
    def calculate_response_length_quality(self, text, optimal_min=30, optimal_max=200):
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