import streamlit as st
import tempfile
import os


def render():
    # Se a analise ja ta na memória, esconde o botao de upload
    if st.session_state.get("analysis_results") is not None:
        nome_projeto = st.session_state.get("last_uploaded_name", "Projeto")
        st.success(f"📦 {nome_projeto} carregado e analisado com sucesso!")

        # Devolve o caminho guardado para o app.py não quebrar
        return st.session_state.get("temp_zip_path")

    # Se nao tem analisa, mostra a caixa de upload normal
    st.subheader("Upload do Projeto")
    uploaded_file = st.file_uploader(
        "Selecione o arquivo .zip para análise",
        type="zip",
        key=st.session_state.uploader_key,
    )

    if uploaded_file is not None:
        # Verifica se esse arquivo já foi processado e salvo no disco nesta sessão
        if (
            "last_uploaded_name" not in st.session_state
            or st.session_state.last_uploaded_name != uploaded_file.name
        ):
            # Se já existia um zip antigo, apaga ele do disco
            if "temp_zip_path" in st.session_state and os.path.exists(
                st.session_state.temp_zip_path
            ):
                try:
                    os.remove(st.session_state.temp_zip_path)
                except Exception:
                    pass  # Se não conseguir apagar, segue o jogo

            # Cria o novo arquivo físico
            with tempfile.NamedTemporaryFile(delete=False, suffix=".zip") as tmp_file:
                tmp_file.write(uploaded_file.getvalue())

                # Guarda na memória o caminho e o nome para não fazer de novo
                st.session_state.temp_zip_path = tmp_file.name
                st.session_state.last_uploaded_name = uploaded_file.name

        # Retorna o caminho para o app.py iniciar a análise
        return st.session_state.temp_zip_path

    return None
