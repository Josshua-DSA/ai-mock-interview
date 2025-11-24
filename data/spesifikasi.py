class CompetencyMatrix:
    """Matriks Kompetensi untuk berbagai posisi (Bahasa Indonesia)"""
    
    def __init__(self):
        self.competencies = {
            'software_engineer': {
                'pengetahuan_teknis': {
                    'weight': 0.35,
                    'keywords': [
                        'algoritma', 'struktur data', 'programming', 'pemrograman', 'kode',
                        'database', 'basis data', 'api', 'framework', 'testing', 'pengujian',
                        'debugging', 'python', 'java', 'javascript', 'sql', 'git', 'version control',
                        'object oriented', 'design pattern', 'web development', 'mobile development'
                    ]
                },
                'pemecahan_masalah': {
                    'weight': 0.25,
                    'keywords': [
                        'solusi', 'menyelesaikan', 'menganalisis', 'optimasi', 'meningkatkan',
                        'tantangan', 'pendekatan', 'strategi', 'metode', 'efisien', 'efektif',
                        'troubleshooting', 'debugging', 'problem solving', 'analytical'
                    ]
                },
                'komunikasi': {
                    'weight': 0.20,
                    'keywords': [
                        'menjelaskan', 'berkomunikasi', 'berkolaborasi', 'tim', 'team',
                        'diskusi', 'presentasi', 'feedback', 'jelas', 'dokumentasi', 'meeting',
                        'koordinasi', 'sharing', 'knowledge transfer'
                    ]
                },
                'adaptabilitas': {
                    'weight': 0.20,
                    'keywords': [
                        'belajar', 'baru', 'perubahan', 'adaptasi', 'fleksibel',
                        'teknologi', 'update', 'berkembang', 'evolusi', 'meningkat',
                        'inovasi', 'trend', 'continuous learning'
                    ]
                }
            },
            'marketing_manager': {
                'pemikiran_strategis': {
                    'weight': 0.30,
                    'keywords': [
                        'strategi', 'perencanaan', 'target', 'pasar', 'market',
                        'kompetitif', 'analisis', 'pertumbuhan', 'visi', 'objektif', 'goals',
                        'roadmap', 'positioning', 'segmentasi', 'market research'
                    ]
                },
                'kreativitas': {
                    'weight': 0.25,
                    'keywords': [
                        'kreatif', 'inovatif', 'kampanye', 'ide', 'brand', 'merek',
                        'konten', 'desain', 'unik', 'original', 'menarik', 'engaging',
                        'storytelling', 'creative thinking', 'branding'
                    ]
                },
                'kepemimpinan': {
                    'weight': 0.25,
                    'keywords': [
                        'memimpin', 'mengelola', 'tim', 'team', 'memotivasi', 'delegasi',
                        'koordinasi', 'menginspirasi', 'membimbing', 'mentor', 'supervisi',
                        'leadership', 'management', 'organizational'
                    ]
                },
                'kemampuan_analitis': {
                    'weight': 0.20,
                    'keywords': [
                        'data', 'metrik', 'metrics', 'roi', 'analytics', 'mengukur',
                        'performa', 'kinerja', 'kpi', 'analisis', 'laporan', 'insight',
                        'reporting', 'dashboard', 'performance'
                    ]
                }
            },
            'data_analyst': {
                'analisis_data': {
                    'weight': 0.35,
                    'keywords': [
                        'data', 'menganalisis', 'statistik', 'python', 'sql', 'query',
                        'excel', 'visualisasi', 'insight', 'pola', 'pattern', 'trend',
                        'exploratory', 'hypothesis', 'correlation', 'regression'
                    ]
                },
                'kemampuan_teknis': {
                    'weight': 0.30,
                    'keywords': [
                        'sql', 'python', 'r', 'tableau', 'powerbi', 'pandas',
                        'numpy', 'database', 'query', 'programming', 'scripting',
                        'data warehouse', 'etl', 'data pipeline', 'visualization'
                    ]
                },
                'pemahaman_bisnis': {
                    'weight': 0.20,
                    'keywords': [
                        'bisnis', 'business', 'stakeholder', 'kebutuhan', 'requirements',
                        'dampak', 'impact', 'keputusan', 'decision', 'nilai', 'value',
                        'objektif', 'strategy', 'revenue', 'profit', 'kpi'
                    ]
                },
                'komunikasi': {
                    'weight': 0.15,
                    'keywords': [
                        'presentasi', 'menjelaskan', 'laporan', 'report', 'visualisasi',
                        'berkomunikasi', 'stakeholder', 'dashboard', 'storytelling',
                        'temuan', 'findings', 'rekomendasi', 'recommendation'
                    ]
                }
            },
            'customer_service': {
                'pelayanan_pelanggan': {
                    'weight': 0.35,
                    'keywords': [
                        'pelanggan', 'customer', 'layanan', 'service', 'memuaskan',
                        'kepuasan', 'satisfaction', 'keluhan', 'complaint', 'solusi',
                        'bantuan', 'membantu', 'responsif', 'ramah', 'profesional'
                    ]
                },
                'komunikasi': {
                    'weight': 0.30,
                    'keywords': [
                        'berkomunikasi', 'mendengarkan', 'listening', 'empati', 'empathy',
                        'menjelaskan', 'jelas', 'sopan', 'persuasif', 'negosiasi',
                        'verbal', 'written', 'articulate'
                    ]
                },
                'pemecahan_masalah': {
                    'weight': 0.20,
                    'keywords': [
                        'menyelesaikan', 'solusi', 'problem solving', 'troubleshooting',
                        'critical thinking', 'analytical', 'cepat', 'efektif', 'efisien'
                    ]
                },
                'kesabaran_adaptabilitas': {
                    'weight': 0.15,
                    'keywords': [
                        'sabar', 'patient', 'tenang', 'calm', 'tekanan', 'pressure',
                        'stress', 'fleksibel', 'adaptasi', 'multitasking', 'prioritas'
                    ]
                }
            },
            'data_scientist': {
                'machine_learning': {
                    'weight': 0.35,
                    'keywords': [
                        'machine learning', 'modeling', 'algoritma', 'regression',
                        'classification', 'clustering', 'neural networks', 'deep learning',
                        'tensorflow', 'pytorch', 'scikit-learn', 'training', 'validation'
                    ]
                },
                'statistika_matematika': {
                    'weight': 0.30,
                    'keywords': [
                        'statistika', 'probabilitas', 'distribusi', 'hypothesis testing',
                        'bayesian', 'inferensi', 'matematika', 'linear algebra',
                        'calculus', 'statistical analysis', 'data analysis'
                    ]
                },
                'pemrograman_teknis': {
                    'weight': 0.20,
                    'keywords': [
                        'python', 'r', 'sql', 'data wrangling', 'data cleaning',
                        'visualisasi', 'tableau', 'powerbi', 'big data', 'hadoop',
                        'spark', 'etl', 'data pipeline'
                    ]
                },
                'komunikasi_bisnis': {
                    'weight': 0.15,
                    'keywords': [
                        'komunikasi', 'business', 'stakeholder', 'insight',
                        'storytelling', 'presentasi', 'laporan', 'decision making',
                        'kebutuhan bisnis', 'business needs'
                    ]
                }
            },
            'data_engineer': {
                'arsitektur_data': {
                    'weight': 0.35,
                    'keywords': [
                        'data architecture', 'data modeling', 'database design',
                        'data warehouse', 'data lake', 'big data', 'hadoop', 'spark',
                        'scalability', 'performance', 'optimization'
                    ]
                },
                'pemrograman_scripting': {
                    'weight': 0.30,
                    'keywords': [
                        'python', 'java', 'scala', 'sql', 'etl', 'data pipeline',
                        'automation', 'scripting', 'api development', 'workflow'
                    ]
                },
                'manajemen_database': {
                    'weight': 0.20,
                    'keywords': [
                        'database', 'sql', 'nosql', 'query optimization', 'indexing',
                        'backup', 'recovery', 'security', 'administration'
                    ]
                },
                'komunikasi_kolaborasi': {
                    'weight': 0.15,
                    'keywords': [
                        'komunikasi', 'collaboration', 'teamwork', 'stakeholder',
                        'documentation', 'knowledge sharing', 'coordination'
                    ]   
                }
            }
        }
    
    def get_position_competencies(self, position):
        return self.competencies.get(position, self.competencies['software_engineer'])


class ScoringRubric:
    """Rubrik Penilaian Detail (Bahasa Indonesia)"""
    
    def __init__(self):
        self.rubric = {
            'kualitas_konten': {
                'sangat_baik': (90, 100, 'Jawaban sangat relevan, komprehensif, dan menunjukkan pemahaman mendalam'),
                'baik': (75, 89, 'Jawaban relevan dan menunjukkan pemahaman yang baik'),
                'cukup': (60, 74, 'Jawaban cukup relevan dengan pemahaman dasar'),
                'perlu_ditingkatkan': (40, 59, 'Jawaban kurang relevan atau pemahaman terbatas'),
                'kurang': (0, 39, 'Jawaban tidak relevan atau menunjukkan kurangnya pemahaman')
            },
            'kelengkapan': {
                'sangat_baik': (90, 100, 'Jawaban sangat lengkap dengan contoh dan detail'),
                'baik': (75, 89, 'Jawaban lengkap dengan beberapa detail'),
                'cukup': (60, 74, 'Jawaban cukup lengkap'),
                'perlu_ditingkatkan': (40, 59, 'Jawaban kurang lengkap'),
                'kurang': (0, 39, 'Jawaban sangat tidak lengkap')
            },
            'kejelasan': {
                'sangat_baik': (90, 100, 'Komunikasi sangat jelas dan terstruktur dengan baik'),
                'baik': (75, 89, 'Komunikasi jelas dan cukup terstruktur'),
                'cukup': (60, 74, 'Komunikasi cukup jelas'),
                'perlu_ditingkatkan': (40, 59, 'Komunikasi kurang jelas'),
                'kurang': (0, 39, 'Komunikasi tidak jelas atau membingungkan')
            },
            'relevansi': {
                'sangat_baik': (90, 100, 'Sangat relevan dengan pertanyaan dan posisi'),
                'baik': (75, 89, 'Relevan dengan pertanyaan'),
                'cukup': (60, 74, 'Cukup relevan'),
                'perlu_ditingkatkan': (40, 59, 'Kurang relevan'),
                'kurang': (0, 39, 'Tidak relevan')
            }
        }
    
    def get_level_from_score(self, score):
        for level, (min_score, max_score, desc) in self.rubric['kualitas_konten'].items():
            if min_score <= score <= max_score:
                return level, desc
        return 'kurang', self.rubric['kualitas_konten']['kurang'][2]