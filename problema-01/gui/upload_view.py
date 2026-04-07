import streamlit as st
import tempfile

def render():
    st.subheader("Upload do Projeto")
    uploaded_file = st.file_uploader("Selecione o arquivo .zip para análise", type="zip")
    
    if uploaded_file is not None:
        # Pega da memória e joga para uma pasta temporária física
        with tempfile.NamedTemporaryFile(delete=False, suffix=".zip") as tmp_file:
            tmp_file.write(uploaded_file.getvalue())
            return tmp_file.name # Retorna o caminho real em texto
            
    return None