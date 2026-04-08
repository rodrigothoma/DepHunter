import streamlit as st
import tempfile
import os


def render():
    st.subheader("Upload do Projeto")
    uploaded_file = st.file_uploader(
        "Selecione o arquivo .zip para análise", 
        type="zip",
        key=st.session_state.uploader_key
    )

    if uploaded_file is not None:
        # 1. Verifica se esse arquivo já foi processado e salvo no disco nesta sessão
        if (
            "last_uploaded_name" not in st.session_state
            or st.session_state.last_uploaded_name != uploaded_file.name
        ):

            # 2. LIXEIRA INTELIGENTE: Se já existia um zip antigo, apaga ele do disco
            if "temp_zip_path" in st.session_state and os.path.exists(
                st.session_state.temp_zip_path
            ):
                try:
                    os.remove(st.session_state.temp_zip_path)
                except Exception:
                    pass  # Se não conseguir apagar, segue o jogo

            # 3. Cria o NOVO arquivo físico
            with tempfile.NamedTemporaryFile(delete=False, suffix=".zip") as tmp_file:
                tmp_file.write(uploaded_file.getvalue())

                # Guarda na memória o caminho e o nome para não fazer de novo nos próximos cliques
                st.session_state.temp_zip_path = tmp_file.name
                st.session_state.last_uploaded_name = uploaded_file.name

        # Retorna o caminho que já estava guardado na memória
        return st.session_state.temp_zip_path

    return None
