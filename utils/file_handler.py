"""
utils/file_handler.py - Handle File Upload dan Ekstraksi
"""
import streamlit as st

def ekstrak_teks_dari_upload(file_upload):
    """
    Ekstrak teks dari file yang diupload
    
    Args:
        file_upload: File yang diupload dari st.file_uploader
        
    Returns:
        str: Teks yang diekstrak dari file
    """
    try:
        if file_upload.type == "text/plain":
            return file_upload.read().decode('utf-8')
        
        elif file_upload.type == "application/pdf":
            try:
                import PyPDF2
                pembaca_pdf = PyPDF2.PdfReader(file_upload)
                teks = ""
                for halaman in pembaca_pdf.pages:
                    teks += halaman.extract_text()
                return teks
            except ImportError:
                st.error("PyPDF2 belum terinstall. Jalankan: pip install PyPDF2")
                return None
            except Exception as e:
                st.error(f"Error membaca PDF: {str(e)}")
                return None
        
        else:
            return file_upload.read().decode('utf-8')
            
    except Exception as e:
        st.error(f"Error ekstraksi file: {str(e)}")
        return None