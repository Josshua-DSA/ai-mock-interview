import numpy as np
import json
import os
from datetime import datetime
from collections import defaultdict
from Competency import CompetencyMatrix, ScoringRubric
from Scorer import MLScorer
from NLP import IndonesianNLPProcessor

class InterviewSimulator:
    """Sistem Simulasi Interview Berbasis AI"""
    
    def __init__(self):
        self.competency_matrix = CompetencyMatrix()
        self.scoring_rubric = ScoringRubric()
        self.nlp_processor = IndonesianNLPProcessor()
        self.ml_scorer = MLScorer()
        self.history_file = 'interview_history.json'
        
        self.history = self.load_history()
        
        # Bank pertanyaan dalam Bahasa Indonesia
        self.question_bank = {
            'software_engineer': [
                "Jelaskan pendekatan Anda dalam menyelesaikan bug yang kompleks di sistem production.",
                "Bagaimana cara Anda memastikan kualitas kode dalam project yang Anda kerjakan?",
                "Ceritakan tentang masalah teknis yang menantang yang pernah Anda selesaikan.",
                "Bagaimana Anda tetap update dengan teknologi dan framework terbaru?",
                "Jelaskan trade-off antara berbagai struktur data yang sering Anda gunakan.",
                "Bagaimana pengalaman Anda bekerja dalam tim development? Berikan contoh konkret.",
                "Apa metodologi pengembangan software yang Anda kuasai dan mengapa?",
                "Ceritakan tentang project coding terbesar yang pernah Anda kerjakan."
            ],
            'marketing_manager': [
                "Jelaskan proses Anda dalam mengembangkan strategi marketing untuk produk baru.",
                "Bagaimana cara Anda mengukur kesuksesan sebuah kampanye marketing?",
                "Ceritakan tentang pengalaman Anda memimpin tim dalam project marketing.",
                "Bagaimana Anda menangani keterbatasan budget dalam campaign marketing?",
                "Apa pendekatan Anda dalam memahami target audience dan perilaku konsumen?",
                "Jelaskan pengalaman Anda dengan digital marketing dan social media strategy.",
                "Bagaimana Anda menghadapi kompetitor yang memiliki budget lebih besar?",
                "Ceritakan tentang kampanye marketing paling sukses yang pernah Anda kelola."
            ],
            'data_analyst': [
                "Bagaimana pendekatan Anda dalam memulai project analisis data yang baru?",
                "Jelaskan pengalaman Anda dengan SQL dan tools visualisasi data.",
                "Bagaimana cara Anda menangani data yang missing atau tidak konsisten?",
                "Jelaskan bagaimana Anda mengkomunikasikan temuan teknis kepada stakeholder non-teknis.",
                "Apa proses Anda untuk memastikan akurasi dan kualitas data?",
                "Ceritakan tentang insight paling berharga yang pernah Anda temukan dari data.",
                "Bagaimana pengalaman Anda dengan statistical analysis dan predictive modeling?",
                "Jelaskan tools dan teknologi data analytics yang Anda kuasai."
            ],
            'customer_service': [
                "Bagaimana cara Anda menangani pelanggan yang marah atau tidak puas?",
                "Ceritakan pengalaman Anda menyelesaikan keluhan pelanggan yang kompleks.",
                "Apa yang Anda lakukan untuk memastikan kepuasan pelanggan?",
                "Bagaimana Anda memprioritaskan tugas ketika menghadapi banyak pelanggan sekaligus?",
                "Jelaskan pendekatan Anda dalam membangun hubungan jangka panjang dengan pelanggan.",
                "Bagaimana Anda tetap sabar dan profesional dalam situasi yang penuh tekanan?",
                "Ceritakan tentang feedback positif yang pernah Anda terima dari pelanggan.",
                "Apa yang membuat Anda passionate dalam melayani pelanggan?"
            ],
            'data_scientist': [
                "Jelaskan pendekatan Anda dalam membangun model machine learning dari awal.",
                "Bagaimana cara Anda menangani overfitting dalam model yang Anda buat?",
                "Ceritakan tentang project data science paling menantang yang pernah Anda kerjakan.",
                "Bagaimana Anda memilih fitur yang relevan untuk model prediktif?",
                "Jelaskan pengalaman Anda dengan big data dan tools yang Anda gunakan.",
                "Bagaimana Anda mengkomunikasikan hasil analisis data kepada tim non-teknis?",
                "Ceritakan tentang algoritma machine learning favorit Anda dan mengapa.",
                "Bagaimana Anda tetap update dengan perkembangan terbaru di bidang data science?"
            ],
            'data_engineer': [
                "Jelaskan pengalaman Anda dalam merancang dan mengimplementasikan data pipeline.",
                "Bagaimana cara Anda memastikan kualitas dan integritas data dalam sistem yang Anda bangun?",
                "Ceritakan tentang tantangan teknis terbesar yang pernah Anda hadapi sebagai data engineer.",
                "Bagaimana Anda mengoptimalkan performa query pada database besar?",
                "Jelaskan pengalaman Anda dengan teknologi big data seperti Hadoop atau Spark.",
                "Bagaimana Anda bekerja sama dengan data scientist dan analyst dalam tim?",
                "Ceritakan tentang sistem penyimpanan data yang pernah Anda rancang.",
                "Apa pendekatan Anda dalam menangani data streaming secara real-time?"
            ]
        }
    
    def start_interview(self, candidate_name, position):
        """Mulai sesi interview"""
        print(f"\n{'='*70}")
        print(f"SIMULASI INTERVIEW KERJA BERBASIS AI")
        print(f"{'='*70}")
        print(f"Nama Kandidat: {candidate_name}")
        print(f"Posisi: {position.replace('_', ' ').title()}")
        print(f"{'='*70}\n")
        
        session = {
            'candidate_name': candidate_name,
            'position': position,
            'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'responses': [],
            'overall_score': 0,
            'competency_scores': {}
        }
        
        questions = self.question_bank.get(position, self.question_bank['software_engineer'])
        
        # Pilih 5 pertanyaan secara acak
        import random
        selected_questions = random.sample(questions, min(5, len(questions)))
        
        for idx, question in enumerate(selected_questions, 1):
            print(f"\n{'─'*70}")
            print(f"Pertanyaan {idx}/{len(selected_questions)}:")
            print(f"{'─'*70}")
            print(f"{question}")
            print(f"\nJawaban Anda: ")
            answer = input().strip()
            
            if not answer:
                answer = "Tidak ada jawaban"
            
            # Analisis jawaban
            analysis = self.analyze_answer(answer, question, position)
            session['responses'].append({
                'question': question,
                'answer': answer,
                'analysis': analysis
            })
            
            print(f"\nSkor: {analysis['total_score']:.1f}/100")
            print(f"{'─'*70}")
        
        # Hitung performa keseluruhan
        self.calculate_overall_performance(session)
        
        # Simpan ke history
        self.save_to_history(session)
        
        # Tampilkan laporan akhir
        self.show_final_report(session)
        
        return session
    
    def analyze_answer(self, answer, question, position):
        """Analisis jawaban menggunakan NLP dan scoring"""
        competencies = self.competency_matrix.get_position_competencies(position)
        
        # Extract keywords dari jawaban
        keywords = self.nlp_processor.extract_keywords(answer)
        
        # Hitung skor kompetensi
        competency_scores = {}
        for comp_name, comp_data in competencies.items():
            similarity = self.nlp_processor.calculate_similarity(
                answer, comp_data['keywords']
            )
            competency_scores[comp_name] = similarity * 100 * comp_data['weight']
        
        # Analisis berbagai aspek
        confidence = self.nlp_processor.analyze_sentiment_confidence(answer)
        length_quality = self.nlp_processor.calculate_response_length_quality(answer)
        
        # Hitung total skor
        content_score = sum(competency_scores.values())
        clarity_score = length_quality * 25
        confidence_score = confidence * 15
        
        total_score = min(100, content_score + clarity_score + confidence_score)
        
        # Dapatkan level rubrik
        level, description = self.scoring_rubric.get_level_from_score(total_score)
        
        # Generate feedback
        feedback = self.generate_feedback(
            total_score, competency_scores, keywords, 
            confidence, length_quality, position
        )
        
        return {
            'total_score': total_score,
            'competency_scores': competency_scores,
            'confidence': confidence,
            'length_quality': length_quality,
            'keywords_found': keywords,
            'level': level,
            'level_description': description,
            'feedback': feedback
        }
    
    def generate_feedback(self, total_score, competency_scores, keywords, 
                         confidence, length_quality, position):
        """Generate feedback yang personal"""
        feedback = {
            'kekuatan': [],
            'area_perbaikan': [],
            'rekomendasi': []
        }
        
        # Analisis kekuatan
        sorted_comps = sorted(competency_scores.items(), 
                            key=lambda x: x[1], reverse=True)
        
        if sorted_comps[0][1] > 15:
            feedback['kekuatan'].append(
                f"Menunjukkan {sorted_comps[0][0].replace('_', ' ')} yang kuat"
            )
        
        if confidence > 0.6:
            feedback['kekuatan'].append(
                "Menunjukkan kepercayaan diri dan kejelasan dalam menjawab"
            )
        
        if length_quality > 0.8:
            feedback['kekuatan'].append(
                "Panjang jawaban seimbang dengan detail yang baik"
            )
        
        if len(keywords) >= 5:
            feedback['kekuatan'].append(
                "Menggunakan terminologi yang relevan dan spesifik"
            )
        
        # Analisis area yang perlu diperbaiki
        weak_comps = [comp for comp, score in sorted_comps if score < 10]
        if weak_comps:
            feedback['area_perbaikan'].append(
                f"Perlu menjelaskan lebih detail tentang: {', '.join([c.replace('_', ' ') for c in weak_comps[:2]])}"
            )
        
        if confidence < 0.4:
            feedback['area_perbaikan'].append(
                "Cobalah untuk lebih percaya diri dalam menyampaikan jawaban"
            )
        
        if length_quality < 0.5:
            feedback['area_perbaikan'].append(
                "Berikan jawaban yang lebih detail dan komprehensif"
            )
        
        if len(keywords) < 5:
            feedback['area_perbaikan'].append(
                "Sertakan lebih banyak istilah teknis dan contoh spesifik"
            )
        
        # Rekomendasi
        if total_score < 70:
            feedback['rekomendasi'].append(
                f"Pelajari lebih dalam tentang kompetensi kunci untuk posisi {position.replace('_', ' ')}"
            )
            feedback['rekomendasi'].append(
                "Gunakan metode STAR (Situation, Task, Action, Result) dalam menjawab"
            )
        
        feedback['rekomendasi'].append(
            "Siapkan contoh-contoh konkret dari pengalaman Anda"
        )
        
        feedback['rekomendasi'].append(
            "Latih komunikasi dengan penjelasan yang terstruktur"
        )
        
        return feedback
    
    def calculate_overall_performance(self, session):
        """Hitung performa keseluruhan"""
        total_score = np.mean([r['analysis']['total_score'] 
                              for r in session['responses']])
        session['overall_score'] = total_score
        
        # Agregasi skor kompetensi
        all_comps = defaultdict(list)
        for response in session['responses']:
            for comp, score in response['analysis']['competency_scores'].items():
                all_comps[comp].append(score)
        
        session['competency_scores'] = {
            comp: np.mean(scores) for comp, scores in all_comps.items()
        }
    
    def show_final_report(self, session):
        """Tampilkan laporan akhir"""
        print(f"\n\n{'='*70}")
        print(f"LAPORAN AKHIR INTERVIEW")
        print(f"{'='*70}")
        print(f"Nama Kandidat: {session['candidate_name']}")
        print(f"Posisi: {session['position'].replace('_', ' ').title()}")
        print(f"Tanggal: {session['timestamp']}")
        print(f"\nSkor Keseluruhan: {session['overall_score']:.1f}/100")
        
        level, desc = self.scoring_rubric.get_level_from_score(
            session['overall_score']
        )
        print(f"Level Performa: {level.upper().replace('_', ' ')}")
        print(f"Deskripsi: {desc}")
        
        print(f"\n{'='*70}")
        print("BREAKDOWN KOMPETENSI:")
        print(f"{'='*70}")
        for comp, score in session['competency_scores'].items():
            bar = '█' * int(score / 3)
            print(f"{comp.replace('_', ' ').title():.<35} {score:>5.1f} {bar}")
        
        print(f"\n{'='*70}")
        print("FEEDBACK DETAIL:")
        print(f"{'='*70}")
        
        # Agregasi semua feedback
        all_strengths = []
        all_improvements = []
        all_recommendations = []
        
        for response in session['responses']:
            feedback = response['analysis']['feedback']
            all_strengths.extend(feedback['kekuatan'])
            all_improvements.extend(feedback['area_perbaikan'])
            all_recommendations.extend(feedback['rekomendasi'])
        
        # Hapus duplikat
        all_strengths = list(set(all_strengths))
        all_improvements = list(set(all_improvements))
        all_recommendations = list(set(all_recommendations))
        
        print("\nKEKUATAN:")
        for strength in all_strengths[:5]:
            print(f"  • {strength}")
        
        if not all_strengths:
            print(f"  • Terus berlatih untuk meningkatkan performa")
        
        print("\nAREA YANG PERLU DIPERBAIKI:")
        for improvement in all_improvements[:5]:
            print(f"  • {improvement}")
        
        if not all_improvements:
            print(f"  • Pertahankan performa yang baik")
        
        print("\nREKOMENDASI:")
        for recommendation in all_recommendations[:5]:
            print(f"  • {recommendation}")
        
        print(f"\n{'='*70}")
        print(f"Terima kasih telah mengikuti simulasi interview!")
        print(f"Hasil interview telah disimpan dalam history.")
        print(f"{'='*70}\n")
    
    def save_to_history(self, session):
        """Simpan sesi ke history"""
        self.history.append(session)
        with open(self.history_file, 'w', encoding='utf-8') as f:
            json.dump(self.history, f, indent=2, ensure_ascii=False)
    
    def load_history(self):
        """Load history dari file"""
        if os.path.exists(self.history_file):
            try:
                with open(self.history_file, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except:
                return []
        return []
    
    def show_history(self):
        """Tampilkan history interview"""
        if not self.history:
            print("\nBelum ada riwayat interview.")
            return
        
        print(f"\n{'='*70}")
        print("RIWAYAT INTERVIEW")
        print(f"{'='*70}")
        
        for idx, session in enumerate(self.history, 1):
            print(f"\n{idx}. {session['candidate_name']} - "
                  f"{session['position'].replace('_', ' ').title()}")
            print(f"   Tanggal: {session['timestamp']}")
            print(f"   Skor: {session['overall_score']:.1f}/100")
            print(f"   Jumlah Pertanyaan: {len(session['responses'])}")
            
            level, _ = self.scoring_rubric.get_level_from_score(
                session['overall_score']
            )
            print(f"   Level: {level.upper().replace('_', ' ')}")
    
    def show_detailed_history(self, index):
        """Tampilkan detail history tertentu"""
        if index < 1 or index > len(self.history):
            print("\nIndex tidak valid.")
            return
        
        session = self.history[index - 1]
        
        print(f"\n{'='*70}")
        print(f"DETAIL RIWAYAT INTERVIEW #{index}")
        print(f"{'='*70}")
        print(f"Nama: {session['candidate_name']}")
        print(f"Posisi: {session['position'].replace('_', ' ').title()}")
        print(f"Tanggal: {session['timestamp']}")
        print(f"Skor Keseluruhan: {session['overall_score']:.1f}/100")
        
        print(f"\n{'─'*70}")
        print("DETAIL PERTANYAAN & JAWABAN:")
        print(f"{'─'*70}")
        
        for idx, response in enumerate(session['responses'], 1):
            print(f"\n{idx}. {response['question']}")
            print(f"\nJawaban: {response['answer'][:200]}{'...' if len(response['answer']) > 200 else ''}")
            print(f"Skor: {response['analysis']['total_score']:.1f}/100")
            print(f"Keywords: {', '.join(response['analysis']['keywords_found'][:5])}")
        
        print(f"\n{'─'*70}")
        print("BREAKDOWN KOMPETENSI:")
        print(f"{'─'*70}")
        for comp, score in session['competency_scores'].items():
            bar = '█' * int(score / 3)
            print(f"{comp.replace('_', ' ').title():.<35} {score:>5.1f} {bar}")
    
    def get_statistics(self):
        """Dapatkan statistik dari history"""
        if not self.history:
            print("\nBelum ada data untuk statistik.")
            return
        
        print(f"\n{'='*70}")
        print("STATISTIK INTERVIEW")
        print(f"{'='*70}")
        
        scores = [s['overall_score'] for s in self.history]
        positions = [s['position'] for s in self.history]
        
        print(f"\nTotal Interview: {len(self.history)}")
        print(f"Rata-rata Skor: {np.mean(scores):.1f}")
        print(f"Skor Tertinggi: {np.max(scores):.1f}")
        print(f"Skor Terendah: {np.min(scores):.1f}")
        print(f"Standar Deviasi: {np.std(scores):.1f}")
        
        print(f"\n{'─'*70}")
        print("STATISTIK PER POSISI:")
        print(f"{'─'*70}")
        for position in set(positions):
            count = positions.count(position)
            avg_score = np.mean([s['overall_score'] for s in self.history 
                                if s['position'] == position])
            print(f"\n{position.replace('_', ' ').title()}:")
            print(f"   • Jumlah Interview: {count}")
            print(f"   • Rata-rata Skor: {avg_score:.1f}")
        
        print(f"\n{'─'*70}")
        print("DISTRIBUSI LEVEL PERFORMA:")
        print(f"{'─'*70}")
        
        level_counts = defaultdict(int)
        for session in self.history:
            level, _ = self.scoring_rubric.get_level_from_score(
                session['overall_score']
            )
            level_counts[level] += 1
        
        for level, count in sorted(level_counts.items(), 
                                   key=lambda x: x[1], reverse=True):
            percentage = (count / len(self.history)) * 100
            bar = '█' * int(percentage / 5)
            print(f"{level.replace('_', ' ').title():.<20} {count:>3} ({percentage:>5.1f}%) {bar}")
    
    def compare_interviews(self):
        """Bandingkan beberapa interview"""
        if len(self.history) < 2:
            print("\nMembutuhkan minimal 2 riwayat interview untuk perbandingan.")
            return
        
        print(f"\n{'='*70}")
        print("PERBANDINGAN INTERVIEW")
        print(f"{'='*70}")
        
        # Ambil 5 interview terakhir
        recent = self.history[-5:]
        
        print(f"\n{'Kandidat':<20} {'Posisi':<20} {'Skor':<10} {'Level':<15}")
        print(f"{'─'*70}")
        
        for session in recent:
            level, _ = self.scoring_rubric.get_level_from_score(
                session['overall_score']
            )
            print(f"{session['candidate_name']:<20} "
                  f"{session['position'].replace('_', ' '):<20} "
                  f"{session['overall_score']:<10.1f} "
                  f"{level.replace('_', ' '):<15}")