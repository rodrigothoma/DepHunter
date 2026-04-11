"""styles.py
Helper para carregar e injetar o CSS global na aplicação Streamlit.
"""

import streamlit as st
from pathlib import Path


def load_css() -> None:
    """Lê o arquivo CSS e injeta no HTML da página."""
    css_path = Path(__file__).parent / "static" / "css" / "styles.css"
    with open(css_path, "r", encoding="utf-8") as f:
        css = f.read()
    st.markdown(f"<style>{css}</style>", unsafe_allow_html=True)
