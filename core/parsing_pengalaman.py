"""
core/parsing_pengalaman.py
===========================
Module untuk parsing pengalaman kerja dari CV
"""

import re
from datetime import datetime

class ExperienceParser:
    """Class untuk parsing pengalaman kerja dari CV"""
    
    def __init__(self):
        """Inisialisasi parser"""
        self.role_keywords = [
            'developer', 'engineer', 'programmer', 'analyst', 'manager', 'machine learning',
            'designer', 'architect', 'consultant', 'specialist', 'lead', 'grafik', 
            'senior', 'junior', 'intern', 'director', 'coordinator', 'airflow',
            'administrator', 'scientist', 'researcher', 'technician', 'data'
        ]
        
        self.experience_patterns = [
            r'(\d+)\+?\s*(?:years?|yr|tahun)',
            r'(\d+)\s*-\s*(\d+)\s*(?:years?|tahun)',
            r'(?:since|sejak)\s*(\d{4})',
            r'(\d{4})\s*-\s*(\d{4}|present|now|sekarang)',
        ]
    
    def parse_pengalaman(self, teks):
        """Parse informasi pengalaman dari CV"""
        return {
            'total_tahun': self._ekstrak_total_tahun(teks),
            'perusahaan': self._ekstrak_perusahaan(teks),
            'peran': self._ekstrak_peran(teks),
            'periode': self._ekstrak_periode(teks)
        }
    
    def _ekstrak_total_tahun(self, teks):
        """Ekstrak total tahun pengalaman"""
        tahun_ditemukan = []
        
        for pattern in self.experience_patterns:
            matches = re.findall(pattern, teks, re.IGNORECASE)
            
            for match in matches:
                if isinstance(match, tuple):
                    if len(match) == 2:
                        try:
                            start = int(match[0])
                            end = int(match[1]) if match[1].isdigit() else datetime.now().year
                            tahun_ditemukan.append(end - start)
                        except:
                            pass
                    else:
                        try:
                            tahun_ditemukan.append(int(match[0]))
                        except:
                            pass
                else:
                    try:
                        tahun_ditemukan.append(int(match))
                    except:
                        pass
        
        return max(tahun_ditemukan) if tahun_ditemukan else 0
    
    def _ekstrak_perusahaan(self, teks):
        """Ekstrak nama perusahaan"""
        company_patterns = [
            r'\b([A-Z][a-z]+(?:\s+[A-Z][a-z]+)*(?:\s+(?:Inc|Ltd|LLC|Corp|Corporation|Company|Co)\.?))\b',
            r'at\s+([A-Z][A-Za-z\s&]+)(?:\s|,|\.|$)',
            r'di\s+([A-Z][A-Za-z\s&]+)(?:\s|,|\.|$)'
        ]
        
        perusahaan = []
        for pattern in company_patterns:
            matches = re.findall(pattern, teks)
            perusahaan.extend(matches)
        
        perusahaan_unik = list(set([p.strip() for p in perusahaan if len(p.strip()) > 3]))
        return perusahaan_unik[:10]
    
    def _ekstrak_peran(self, teks):
        """Ekstrak peran/posisi pekerjaan"""
        teks_lower = teks.lower()
        peran_ditemukan = []
        
        for role in self.role_keywords:
            pattern = r'(?:\w+\s+){0,2}' + role + r'(?:\s+\w+){0,2}'
            matches = re.findall(pattern, teks_lower)
            
            for match in matches:
                peran_bersih = match.strip()
                if len(peran_bersih) > 5:
                    peran_ditemukan.append(peran_bersih)
        
        return list(set(peran_ditemukan))[:10]
    
    def _ekstrak_periode(self, teks):
        """Ekstrak periode kerja"""
        periode_pattern = r'(\d{4})\s*-\s*(\d{4}|present|now|sekarang)'
        matches = re.findall(periode_pattern, teks, re.IGNORECASE)
        
        periode = []
        for match in matches:
            start = match[0]
            end = match[1] if match[1].isdigit() else str(datetime.now().year)
            periode.append(f"{start}-{end}")
        
        return periode[:10]