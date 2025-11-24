"""
core/competency.py
==================
Module untuk Competency Matrix dan Scoring Rubric (Enhanced)

Fitur:
- Matriks kompetensi per posisi dengan bobot yang lebih adil
- Scoring rubric yang lebih akurat
- Partial matching untuk keyword
- Multi-level scoring system
"""

import re


class CompetencyMatrix:
    """Matriks Kompetensi untuk berbagai posisi (Enhanced)"""
    
    def __init__(self):
        """Inisialisasi dengan competency matrix yang lebih komprehensif"""
        self.competencies = {
            'software_engineer': {
                'pengetahuan_teknis': {
                    'weight': 0.30,  # Dikurangi dari 0.35
                    'min_score': 40,  # Skor minimum yang fair
                    'keywords': [
                        # Core programming
                        'algoritma', 'algorithm', 'struktur data', 'data structure',
                        'programming', 'pemrograman', 'kode', 'code', 'coding',
                        # Database
                        'database', 'basis data', 'sql', 'query', 'orm',
                        # Web & API
                        'api', 'rest', 'graphql', 'http', 'endpoint',
                        'framework', 'library', 'package',
                        # Testing & Quality
                        'testing', 'pengujian', 'unit test', 'integration test',
                        'debugging', 'bug', 'error handling', 'exception',
                        # Languages
                        'python', 'java', 'javascript', 'typescript', 'c++', 'go', 'php',
                        # Tools
                        'git', 'github', 'gitlab', 'version control', 'docker', 'kubernetes',
                        # Concepts
                        'object oriented', 'oop', 'functional', 'design pattern',
                        'clean code', 'best practice', 'solid',
                        # Development
                        'web development', 'mobile development', 'frontend', 'backend',
                        'fullstack', 'devops', 'ci cd', 'deployment'
                    ],
                    'partial_keywords': ['develop', 'build', 'implement', 'create', 'design']
                },
                'pemecahan_masalah': {
                    'weight': 0.25,
                    'min_score': 50,
                    'keywords': [
                        'solusi', 'solution', 'menyelesaikan', 'solve', 'resolved',
                        'menganalisis', 'analyze', 'analysis', 'optimasi', 'optimize', 'optimization',
                        'meningkatkan', 'improve', 'enhancement', 'better',
                        'tantangan', 'challenge', 'problem', 'issue',
                        'pendekatan', 'approach', 'strategi', 'strategy', 'metode', 'method',
                        'efisien', 'efficient', 'efektif', 'effective', 'performance',
                        'troubleshooting', 'debugging', 'fix', 'resolve',
                        'problem solving', 'analytical', 'critical thinking'
                    ],
                    'partial_keywords': ['solv', 'fix', 'improv', 'optim', 'enhanc']
                },
                'komunikasi': {
                    'weight': 0.20,
                    'min_score': 55,
                    'keywords': [
                        'menjelaskan', 'explain', 'berkomunikasi', 'communicate', 'communication',
                        'berkolaborasi', 'collaborate', 'collaboration', 'tim', 'team', 'teamwork',
                        'diskusi', 'discuss', 'discussion', 'presentasi', 'presentation', 'present',
                        'feedback', 'review', 'code review', 'peer review',
                        'jelas', 'clear', 'clarity', 'dokumentasi', 'documentation', 'document',
                        'meeting', 'standup', 'sprint', 'koordinasi', 'coordinate',
                        'sharing', 'share', 'knowledge transfer', 'mentor', 'mentoring'
                    ],
                    'partial_keywords': ['explain', 'discuss', 'present', 'share', 'collab']
                },
                'adaptabilitas': {
                    'weight': 0.25,
                    'min_score': 50,
                    'keywords': [
                        'belajar', 'learn', 'learning', 'study', 'research',
                        'baru', 'new', 'latest', 'modern', 'current',
                        'perubahan', 'change', 'adaptasi', 'adapt', 'flexible', 'fleksibel',
                        'teknologi', 'technology', 'tech', 'stack',
                        'update', 'upgrade', 'migrate', 'migration',
                        'berkembang', 'grow', 'growth', 'evolusi', 'evolution', 'evolve',
                        'meningkat', 'increase', 'better', 'improvement',
                        'inovasi', 'innovation', 'innovate', 'trend', 'trending',
                        'continuous learning', 'self learning', 'autodidact',
                        'quick learner', 'fast learner', 'eager to learn'
                    ],
                    'partial_keywords': ['learn', 'adapt', 'grow', 'evolv', 'innov']
                }
            },
            
            'marketing_manager': {
                'pemikiran_strategis': {
                    'weight': 0.28,  # Lebih balance
                    'min_score': 45,
                    'keywords': [
                        'strategi', 'strategy', 'strategic', 'perencanaan', 'planning', 'plan',
                        'target', 'goal', 'objective', 'kpi', 'metric',
                        'pasar', 'market', 'marketplace', 'audience', 'customer',
                        'kompetitif', 'competitive', 'competitor', 'competition',
                        'analisis', 'analysis', 'analyze', 'research',
                        'pertumbuhan', 'growth', 'scale', 'expansion',
                        'visi', 'vision', 'mission', 'roadmap',
                        'positioning', 'segmentasi', 'segment', 'target market',
                        'market research', 'consumer insight', 'market trend'
                    ],
                    'partial_keywords': ['strategi', 'rencana', 'analis', 'target', 'market']
                },
                'kreativitas': {
                    'weight': 0.24,
                    'min_score': 50,
                    'keywords': [
                        'kreatif', 'creative', 'creativity', 'inovatif', 'innovative', 'innovation',
                        'kampanye', 'campaign', 'promotion', 'promosi',
                        'ide', 'idea', 'concept', 'konsep', 'brainstorm',
                        'brand', 'branding', 'merek', 'brand identity',
                        'konten', 'content', 'storytelling', 'narrative',
                        'desain', 'design', 'visual', 'aesthetic',
                        'unik', 'unique', 'original', 'fresh', 'new',
                        'menarik', 'engaging', 'attractive', 'compelling',
                        'viral', 'trending', 'buzz', 'awareness'
                    ],
                    'partial_keywords': ['creat', 'innov', 'design', 'brand', 'content']
                },
                'kepemimpinan': {
                    'weight': 0.24,
                    'min_score': 50,
                    'keywords': [
                        'memimpin', 'lead', 'leadership', 'leader',
                        'mengelola', 'manage', 'management', 'manager',
                        'tim', 'team', 'teamwork', 'crew', 'staff',
                        'memotivasi', 'motivate', 'motivation', 'inspire',
                        'delegasi', 'delegate', 'assign', 'distribute',
                        'koordinasi', 'coordinate', 'organize', 'orchestrate',
                        'membimbing', 'guide', 'mentor', 'coach', 'training',
                        'supervisi', 'supervise', 'oversight', 'monitor',
                        'decision making', 'keputusan', 'decide',
                        'organizational', 'people management'
                    ],
                    'partial_keywords': ['lead', 'manag', 'mentor', 'coordinat', 'supervis']
                },
                'kemampuan_analitis': {
                    'weight': 0.24,
                    'min_score': 45,
                    'keywords': [
                        'data', 'analytics', 'analysis', 'analyze',
                        'metrik', 'metric', 'metrics', 'measurement',
                        'roi', 'return on investment', 'roas',
                        'mengukur', 'measure', 'track', 'monitoring',
                        'performa', 'performance', 'kinerja', 'result',
                        'kpi', 'key performance indicator',
                        'analisis', 'insight', 'finding', 'conclusion',
                        'laporan', 'report', 'reporting', 'dashboard',
                        'conversion', 'engagement', 'reach', 'impression'
                    ],
                    'partial_keywords': ['data', 'analy', 'metric', 'measur', 'track']
                }
            },
            
            'data_analyst': {
                'analisis_data': {
                    'weight': 0.32,  # Lebih balance
                    'min_score': 40,
                    'keywords': [
                        'data', 'dataset', 'big data', 'data mining',
                        'menganalisis', 'analyze', 'analysis', 'analytical',
                        'statistik', 'statistics', 'statistical', 'probability',
                        'python', 'pandas', 'numpy', 'scipy',
                        'sql', 'query', 'database', 'data warehouse',
                        'excel', 'spreadsheet', 'pivot', 'formula',
                        'visualisasi', 'visualization', 'chart', 'graph', 'plot',
                        'insight', 'finding', 'discovery', 'pattern',
                        'pola', 'trend', 'trending', 'correlation',
                        'exploratory', 'eda', 'hypothesis', 'testing',
                        'regression', 'classification', 'clustering',
                        'machine learning', 'ml', 'predictive', 'model'
                    ],
                    'partial_keywords': ['data', 'analy', 'statist', 'visual', 'insight']
                },
                'kemampuan_teknis': {
                    'weight': 0.28,
                    'min_score': 40,
                    'keywords': [
                        'sql', 'postgresql', 'mysql', 'oracle', 'nosql',
                        'python', 'r', 'scala', 'julia',
                        'tableau', 'powerbi', 'power bi', 'looker', 'qlik',
                        'pandas', 'numpy', 'matplotlib', 'seaborn', 'plotly',
                        'database', 'query', 'join', 'aggregation',
                        'programming', 'scripting', 'automation',
                        'data warehouse', 'data lake', 'etl', 'elt',
                        'data pipeline', 'workflow', 'airflow',
                        'api', 'rest', 'json', 'xml', 'csv',
                        'spark', 'hadoop', 'hive', 'kafka'
                    ],
                    'partial_keywords': ['sql', 'python', 'data', 'query', 'visual']
                },
                'pemahaman_bisnis': {
                    'weight': 0.22,
                    'min_score': 50,
                    'keywords': [
                        'bisnis', 'business', 'commercial', 'enterprise',
                        'stakeholder', 'client', 'customer', 'user',
                        'kebutuhan', 'need', 'requirement', 'demand',
                        'dampak', 'impact', 'effect', 'influence',
                        'keputusan', 'decision', 'decision making',
                        'nilai', 'value', 'benefit', 'advantage',
                        'objektif', 'objective', 'goal', 'target',
                        'strategy', 'strategic', 'tactical',
                        'revenue', 'profit', 'cost', 'budget',
                        'kpi', 'metric', 'performance', 'growth'
                    ],
                    'partial_keywords': ['business', 'stakeholder', 'impact', 'value', 'strateg']
                },
                'komunikasi': {
                    'weight': 0.18,
                    'min_score': 55,
                    'keywords': [
                        'presentasi', 'presentation', 'present', 'demo',
                        'menjelaskan', 'explain', 'clarify', 'describe',
                        'laporan', 'report', 'reporting', 'documentation',
                        'visualisasi', 'visualization', 'dashboard', 'chart',
                        'berkomunikasi', 'communicate', 'communication',
                        'stakeholder', 'meeting', 'discussion',
                        'storytelling', 'narrative', 'story',
                        'temuan', 'finding', 'insight', 'discovery',
                        'rekomendasi', 'recommendation', 'suggestion', 'advice'
                    ],
                    'partial_keywords': ['explain', 'present', 'report', 'commun', 'visual']
                }
            },
            
            'customer_service': {
                'pelayanan_pelanggan': {
                    'weight': 0.32,  # Lebih balance
                    'min_score': 45,
                    'keywords': [
                        'pelanggan', 'customer', 'client', 'consumer',
                        'layanan', 'service', 'support', 'assistance',
                        'memuaskan', 'satisfy', 'satisfaction', 'happy',
                        'kepuasan', 'satisfaction', 'experience', 'cx',
                        'keluhan', 'complaint', 'issue', 'problem',
                        'solusi', 'solution', 'resolve', 'fix',
                        'bantuan', 'help', 'assist', 'support',
                        'membantu', 'helpful', 'helping', 'assist',
                        'responsif', 'responsive', 'quick', 'fast',
                        'ramah', 'friendly', 'polite', 'courteous',
                        'profesional', 'professional', 'excellence'
                    ],
                    'partial_keywords': ['customer', 'service', 'help', 'support', 'satisf']
                },
                'komunikasi': {
                    'weight': 0.28,
                    'min_score': 50,
                    'keywords': [
                        'berkomunikasi', 'communicate', 'communication',
                        'mendengarkan', 'listen', 'listening', 'active listening',
                        'empati', 'empathy', 'empathetic', 'understanding',
                        'menjelaskan', 'explain', 'clarify', 'clear',
                        'jelas', 'clearly', 'clarity', 'articulate',
                        'sopan', 'polite', 'respectful', 'courteous',
                        'persuasif', 'persuasive', 'convince',
                        'negosiasi', 'negotiate', 'negotiation',
                        'verbal', 'written', 'email', 'phone', 'chat'
                    ],
                    'partial_keywords': ['commun', 'listen', 'explain', 'empat', 'clear']
                },
                'pemecahan_masalah': {
                    'weight': 0.22,
                    'min_score': 50,
                    'keywords': [
                        'menyelesaikan', 'solve', 'resolve', 'fix',
                        'solusi', 'solution', 'answer', 'resolution',
                        'problem solving', 'troubleshooting',
                        'critical thinking', 'analytical', 'analyze',
                        'cepat', 'quick', 'fast', 'swift', 'prompt',
                        'efektif', 'effective', 'efisien', 'efficient',
                        'creative', 'alternative', 'workaround'
                    ],
                    'partial_keywords': ['solv', 'fix', 'resolv', 'quick', 'effic']
                },
                'kesabaran_adaptabilitas': {
                    'weight': 0.18,
                    'min_score': 55,
                    'keywords': [
                        'sabar', 'patient', 'patience', 'perseverance',
                        'tenang', 'calm', 'composed', 'cool',
                        'tekanan', 'pressure', 'stress', 'stressful',
                        'stress management', 'handle pressure',
                        'fleksibel', 'flexible', 'adaptasi', 'adapt', 'adaptable',
                        'multitasking', 'multi task', 'juggle',
                        'prioritas', 'prioritize', 'priority', 'urgent'
                    ],
                    'partial_keywords': ['patient', 'calm', 'adapt', 'flexible', 'multi']
                }
            },
            'data_scientist': {
                'machine_learning': {
                    'weight': 0.32,
                    'min_score': 40,
                    'keywords': [
                        'machine learning', 'ml', 'deep learning', 'neural network',
                        'model', 'algorithm', 'supervised', 'unsupervised',
                        'classification', 'regression', 'clustering',
                        'random forest', 'decision tree', 'svm', 'knn',
                        'gradient boosting', 'xgboost', 'lightgbm',
                        'tensorflow', 'pytorch', 'keras', 'scikit-learn', 'sklearn',
                        'training', 'validation', 'testing', 'cross validation',
                        'hyperparameter', 'tuning', 'optimization',
                        'overfitting', 'underfitting', 'bias', 'variance',
                        'feature engineering', 'feature selection',
                        'accuracy', 'precision', 'recall', 'f1 score', 'auc', 'roc'
                    ],
                    'partial_keywords': ['model', 'train', 'predict', 'algorithm', 'learn']
                        },
                'statistical_analysis': {
                    'weight': 0.28,
                    'min_score': 45,
                    'keywords': [
                        'statistics', 'statistical', 'statistik', 'analisis statistik',
                        'probability', 'probabilitas', 'distribution', 'distribusi',
                        'hypothesis', 'hypothesis testing', 'uji hipotesis',
                        'correlation', 'korelasi', 'causation', 'kausalitas',
                        'regression', 'regresi', 'linear', 'logistic',
                        'anova', 'chi-square', 't-test', 'z-test',
                        'confidence interval', 'p-value', 'significance',
                        'mean', 'median', 'mode', 'variance', 'standard deviation',
                        'outlier', 'anomaly', 'normalization', 'standardization',
                        'sampling', 'population', 'inference'
                    ],
                    'partial_keywords': ['statist', 'probabil', 'hypothes', 'correlat', 'regress']
                },
                'data_processing': {
                    'weight': 0.22,
                    'min_score': 45,
                    'keywords': [
                        'data cleaning', 'data preprocessing', 'data wrangling',
                        'missing data', 'imputation', 'handling missing',
                        'pandas', 'numpy', 'scipy', 'data manipulation',
                        'data transformation', 'encoding', 'categorical',
                        'normalization', 'scaling', 'standardization',
                        'feature extraction', 'dimensionality reduction',
                        'pca', 'principal component', 't-sne',
                        'big data', 'spark', 'hadoop', 'distributed computing',
                        'sql', 'database', 'query', 'etl',
                        'data pipeline', 'workflow', 'automation'
                    ],
                    'partial_keywords': ['data', 'process', 'clean', 'transform', 'extract']
                },
                'communication': {
                    'weight': 0.18,
                    'min_score': 50,
                    'keywords': [
                        'visualization', 'visualisasi', 'chart', 'plot', 'graph',
                        'matplotlib', 'seaborn', 'plotly', 'tableau', 'powerbi',
                        'dashboard', 'report', 'reporting', 'presentation',
                        'storytelling', 'insight', 'finding', 'recommendation',
                        'stakeholder', 'business', 'non-technical', 'explain',
                        'communicate', 'present', 'document', 'documentation',
                        'jupyter', 'notebook', 'markdown'
                    ],
                    'partial_keywords': ['visual', 'present', 'explain', 'communic', 'report']
                }
            },

            'data_engineer': {
                'data_pipeline': {
                    'weight': 0.32,
                    'min_score': 40,
                    'keywords': [
                        'pipeline', 'data pipeline', 'etl', 'elt', 'extract transform load',
                        'airflow', 'luigi', 'prefect', 'dagster',
                        'workflow', 'orchestration', 'scheduling', 'automation',
                        'batch processing', 'stream processing', 'real-time',
                        'kafka', 'spark', 'flink', 'storm',
                        'data ingestion', 'data integration', 'data flow',
                        'distributed system', 'parallel processing',
                        'scalability', 'reliability', 'fault tolerance',
                        'monitoring', 'logging', 'alerting',
                        'data quality', 'validation', 'testing'
                    ],
                    'partial_keywords': ['pipeline', 'etl', 'stream', 'process', 'workflow']
                },
                'database_management': {
                    'weight': 0.30,
                    'min_score': 40,
                    'keywords': [
                        'database', 'sql', 'nosql', 'rdbms',
                        'postgresql', 'mysql', 'oracle', 'sql server',
                        'mongodb', 'cassandra', 'redis', 'elasticsearch',
                        'data warehouse', 'data lake', 'datalake',
                        'snowflake', 'redshift', 'bigquery', 'synapse',
                        'query', 'optimization', 'indexing', 'partitioning',
                        'performance tuning', 'query optimization',
                        'schema', 'modeling', 'normalization', 'denormalization',
                        'acid', 'transaction', 'consistency', 'durability',
                        'backup', 'recovery', 'replication', 'sharding'
                    ],
                    'partial_keywords': ['database', 'sql', 'query', 'warehous', 'optimiz']
                },
                'system_design': {
                    'weight': 0.22,
                    'min_score': 45,
                    'keywords': [
                        'architecture', 'system design', 'infrastructure',
                        'cloud', 'aws', 'azure', 'gcp', 'google cloud',
                        's3', 'lambda', 'ec2', 'emr', 'glue',
                        'docker', 'kubernetes', 'container', 'orchestration',
                        'microservices', 'api', 'rest', 'grpc',
                        'scalability', 'performance', 'optimization',
                        'distributed system', 'distributed computing',
                        'hadoop', 'spark', 'hive', 'presto',
                        'data modeling', 'schema design',
                        'security', 'encryption', 'authentication', 'authorization'
                    ],
                    'partial_keywords': ['architect', 'design', 'cloud', 'system', 'scalab']
                },
                'collaboration': {
                    'weight': 0.16,
                    'min_score': 50,
                    'keywords': [
                         'kolaborasi','collaboration','tim','team', 'teamwork', 'cross-functional',
                        'data scientist', 'analyst', 'engineer', 'stakeholder',
                        'communicate', 'communication', 'meeting', 'discussion',
                        'documentation', 'document', 'wiki', 'confluence',
                        'git', 'version control', 'code review', 'pull request',
                        'agile', 'scrum', 'sprint', 'jira',
                        'requirement', 'specification', 'design document',
                        'best practice', 'standard', 'guideline'
                    ],
                    'partial_keywords': ['team', 'collabor', 'communic', 'document', 'agile']
                }
            }
        }
    
    def get_position_competencies(self, position):
        """Get competencies untuk posisi tertentu"""
        position_lower = position.lower().replace(' ', '_')
        return self.competencies.get(position_lower, self.competencies['software_engineer'])
    
    def calculate_competency_score(self, text, position='software_engineer'):
        """
        Hitung skor kompetensi berdasarkan teks jawaban
        
        Args:
            text (str): Teks jawaban
            position (str): Posisi pekerjaan
            
        Returns:
            dict: Skor per kompetensi dan overall
        """
        text_lower = text.lower()
        competencies = self.get_position_competencies(position)
        
        scores = {}
        total_weighted_score = 0
        
        for comp_name, comp_data in competencies.items():
            # Hitung keyword matches
            exact_matches = sum(1 for kw in comp_data['keywords'] if kw in text_lower)
            
            # Partial matches (lebih fleksibel)
            partial_matches = 0
            if 'partial_keywords' in comp_data:
                for partial_kw in comp_data['partial_keywords']:
                    if partial_kw in text_lower:
                        partial_matches += 0.5  # Partial match = 0.5 poin
            
            # Total matches
            total_matches = exact_matches + partial_matches
            
            # Hitung skor (0-100)
            # Formula yang lebih adil: base score + matches contribution
            min_score = comp_data.get('min_score', 40)
            max_keywords = len(comp_data['keywords'])
            
            if total_matches == 0:
                raw_score = min_score * 0.6  # Minimal 60% dari min_score
            else:
                # Skor meningkat lebih cepat dengan matches
                match_ratio = min(total_matches / (max_keywords * 0.15), 1.0)  # Perlu 15% keywords
                raw_score = min_score + (match_ratio * (100 - min_score))
            
            # Normalisasi ke 0-100
            final_score = min(100, max(0, raw_score))
            
            scores[comp_name] = {
                'score': final_score,
                'weight': comp_data['weight'],
                'exact_matches': exact_matches,
                'partial_matches': partial_matches,
                'total_matches': total_matches
            }
            
            # Weighted contribution
            total_weighted_score += final_score * comp_data['weight']
        
        scores['overall_competency_score'] = total_weighted_score
        scores['position'] = position
        
        return scores


class ScoringRubric:
    """Rubrik Penilaian Detail (Enhanced dengan scoring yang lebih adil)"""
    
    def __init__(self):
        """Inisialisasi rubrik dengan threshold yang lebih realistis"""
        self.rubric = {
            'kualitas_konten': {
                'sangat_baik': (85, 100, 'Jawaban sangat relevan, komprehensif, dan menunjukkan pemahaman mendalam'),
                'baik': (70, 84, 'Jawaban relevan dan menunjukkan pemahaman yang baik'),
                'cukup': (55, 69, 'Jawaban cukup relevan dengan pemahaman dasar'),
                'perlu_ditingkatkan': (40, 54, 'Jawaban kurang relevan atau pemahaman terbatas'),
                'kurang': (0, 39, 'Jawaban tidak relevan atau menunjukkan kurangnya pemahaman')
            },
            'kelengkapan': {
                'sangat_baik': (85, 100, 'Jawaban sangat lengkap dengan contoh dan detail spesifik'),
                'baik': (70, 84, 'Jawaban lengkap dengan beberapa detail relevan'),
                'cukup': (55, 69, 'Jawaban cukup lengkap, bisa lebih detail'),
                'perlu_ditingkatkan': (40, 54, 'Jawaban kurang lengkap, butuh lebih banyak detail'),
                'kurang': (0, 39, 'Jawaban sangat tidak lengkap atau terlalu singkat')
            },
            'kejelasan': {
                'sangat_baik': (85, 100, 'Komunikasi sangat jelas, terstruktur, dan mudah dipahami'),
                'baik': (70, 84, 'Komunikasi jelas dan cukup terstruktur'),
                'cukup': (55, 69, 'Komunikasi cukup jelas, ada bagian yang bisa diperbaiki'),
                'perlu_ditingkatkan': (40, 54, 'Komunikasi kurang jelas, sulit dipahami di beberapa bagian'),
                'kurang': (0, 39, 'Komunikasi tidak jelas atau sangat membingungkan')
            },
            'relevansi': {
                'sangat_baik': (85, 100, 'Sangat relevan dengan pertanyaan dan sesuai dengan posisi'),
                'baik': (70, 84, 'Relevan dengan pertanyaan dan konteks'),
                'cukup': (55, 69, 'Cukup relevan, ada beberapa bagian yang menyimpang'),
                'perlu_ditingkatkan': (40, 54, 'Kurang relevan dengan pertanyaan'),
                'kurang': (0, 39, 'Tidak relevan atau keluar dari topik')
            },
            'kedalaman': {
                'sangat_baik': (85, 100, 'Menunjukkan pemahaman mendalam dengan contoh konkret'),
                'baik': (70, 84, 'Menunjukkan pemahaman yang baik dengan beberapa detail'),
                'cukup': (55, 69, 'Pemahaman cukup, perlu lebih dalam'),
                'perlu_ditingkatkan': (40, 54, 'Pemahaman superficial, kurang mendalam'),
                'kurang': (0, 39, 'Tidak menunjukkan pemahaman yang memadai')
            }
        }
    
    def get_level_from_score(self, score, category='kualitas_konten'):
        """
        Dapatkan level dan deskripsi berdasarkan skor
        
        Args:
            score (float): Nilai skor (0-100)
            category (str): Kategori rubrik
            
        Returns:
            tuple: (level, description)
        """
        rubric_category = self.rubric.get(category, self.rubric['kualitas_konten'])
        
        for level, (min_score, max_score, desc) in rubric_category.items():
            if min_score <= score <= max_score:
                return level, desc
        
        return 'kurang', rubric_category['kurang'][2]
    
    def get_overall_assessment(self, score):
        """
        Dapatkan penilaian keseluruhan
        
        Args:
            score (float): Skor keseluruhan
            
        Returns:
            dict: Assessment lengkap
        """
        level, description = self.get_level_from_score(score)
        
        # Tambahan feedback
        feedback = []
        if score >= 85:
            feedback.append("Performa sangat baik! Teruskan!")
        elif score >= 70:
            feedback.append("Performa baik. Ada ruang untuk perbaikan kecil.")
        elif score >= 55:
            feedback.append("Performa cukup. Fokus pada detail dan kedalaman jawaban.")
        elif score >= 40:
            feedback.append("Perlu peningkatan. Latih komunikasi dan pemahaman teknis.")
        else:
            feedback.append("Perlu banyak perbaikan. Latihan lebih intensif diperlukan.")
        
        return {
            'score': score,
            'level': level,
            'description': description,
            'feedback': feedback,
            'color': self._get_color_code(score)
        }
    
    def _get_color_code(self, score):
        """Helper untuk color coding"""
        if score >= 85:
            return 'green'
        elif score >= 70:
            return 'blue'
        elif score >= 55:
            return 'yellow'
        elif score >= 40:
            return 'orange'
        else:
            return 'red'