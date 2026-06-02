"""
Helper module to load and inject global CSS into the Streamlit application.
"""

import streamlit as st
from pathlib import Path


def load_css() -> None:
    """Reads the CSS file and injects it into the page's HTML."""
    css_path = Path(__file__).parent / "static" / "css" / "styles.css"
    with open(css_path, "r", encoding="utf-8") as f:
        css = f.read()
    st.markdown(f"<style>{css}</style>", unsafe_allow_html=True)
