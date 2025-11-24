"""
components/styles.py - CSS dan Styling
"""
import streamlit as st

def load_custom_css():
    """Load custom CSS untuk aplikasi"""
    st.markdown("""
    <style>
        .main-header {
            font-size: 3rem;
            font-weight: bold;
            color: #1E88E5;
            text-align: center;
            margin-bottom: 2rem;
        }
        .sub-header {
            font-size: 1.5rem;
            color: #424242;
            margin-bottom: 1rem;
        }
        .metric-card {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            padding: 1.5rem;
            border-radius: 10px;
            color: white;
            margin: 1rem 0;
        }
        .skill-badge {
            display: inline-block;
            background-color: #E3F2FD;
            color: #1976D2;
            padding: 0.5rem 1rem;
            border-radius: 20px;
            margin: 0.25rem;
            font-weight: 500;
        }
        .score-excellent {
            color: #4CAF50;
            font-weight: bold;
            font-size: 1.2rem;
        }
        .score-good {
            color: #8BC34A;
            font-weight: bold;
            font-size: 1.2rem;
        }
        .score-average {
            color: #FFC107;
            font-weight: bold;
            font-size: 1.2rem;
        }
        .score-poor {
            color: #FF5722;
            font-weight: bold;
            font-size: 1.2rem;
        }
        .question-box {
            background: linear-gradient(135deg, #2196F3 0%, #1976D2 100%);
            padding: 2rem;
            border-radius: 10px;
            margin: 1rem 0;
            box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
        }
        .question-text {
            color: #1976D2;
            margin: 0;
            font-size: 1.2rem;
        }
        .stButton>button {
            background-color: #1E88E5;
            color: white;
            font-weight: bold;
            border-radius: 8px;
            padding: 0.5rem 2rem;
            border: none;
            transition: all 0.3s;
        }
        .stButton>button:hover {
            background-color: #1565C0;
            transform: scale(1.05);
        }
    </style>
    """, unsafe_allow_html=True)