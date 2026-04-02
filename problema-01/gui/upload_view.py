"""
UPLOAD VIEW TESTE PRA EU RODAR O APP.PY
"""

import streamlit as st


def render():
    st.subheader("Upload do Projeto")
    file = st.file_uploader("Selecione o arquivo .zip", type="zip")
    return file
