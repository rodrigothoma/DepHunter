import streamlit as st
import os
from main import rodar_dephunter
from gui import upload_view, zombie_view, ghost_view, outdated_view, export_view


def main():
    st.set_page_config(page_title="DepHunter", page_icon="🛡️", layout="wide")

    # --- ESTILIZAÇÃO CUSTOMIZADA ---
    st.markdown(
        """
        <style>
        .main-title {
            font-size: 50px;
            font-weight: 800;
            color: #FF4B4B; 
            text-align: center;
            margin-bottom: 0px;
        }
        .sub-title {
            font-size: 18px;
            color: #808495;
            text-align: center;
            margin-bottom: 30px;
        }
        </style>
        <div class="main-title">🛡️ DepHunter</div>
        <div class="sub-title">Static Dependency Analysis Tool</div>
    """,
        unsafe_allow_html=True,
    )

    # --- INICIALIZAÇÃO DO ESTADO ---
    # Guarda os resultados da análise para não rodar de novo à toa
    if "analysis_results" not in st.session_state:
        st.session_state.analysis_results = None
    if "current_file" not in st.session_state:
        st.session_state.current_file = None

    if "uploader_key" not in st.session_state:
        st.session_state.uploader_key = 0

    # --- BARRA LATERAL ---
    with st.sidebar:
        st.header("⚙️ Painel de Controle")
        demo_mode = st.checkbox("Ativar Modo de Demonstração")

        if demo_mode:
            st.info(
                "🚀 **Modo Demo Ativo**\n\nIgnorando upload externo e carregando banco de dados de teste."
            )

        # Só mostra o botão de reset se já existir alguma análise feita
        if st.session_state.analysis_results is not None:
            st.markdown("---")
            if st.button("🔄 Analisar Novo Projeto", use_container_width=True):
                # Limpa as variáveis da memória (simulando um F5 no backend)
                for key in ["analysis_results", "current_file", "last_uploaded_name", "temp_zip_path"]:
                    st.session_state.pop(key, None)

                st.session_state.uploader_key += 1
                    
                # Recarrega a página instantaneamente
                st.rerun()
                
        st.markdown("---")
        st.caption("Desenvolvido por: Grupo 02 - RP III")

    # --- LÓGICA DE SELEÇÃO DE ARQUIVO ---
    uploaded_zip_path = None

    if demo_mode:
        caminho_fake = "dephunter/ingestion/projeto_fake_2.zip"
        if os.path.exists(caminho_fake):
            uploaded_zip_path = caminho_fake
        else:
            st.error(f"❌ Erro: Arquivo {caminho_fake} não encontrado na raiz.")
    else:
        # A responsabilidade do arquivo temporário e da lixeira agora é do upload_view
        uploaded_zip_path = upload_view.render()

    # --- EXECUÇÃO DO MOTOR (AGORA COM CACHE NO SESSION STATE) ---
    if uploaded_zip_path:
        # Só roda o motor se o arquivo for novo ou se ainda não houver resultado
        if (
            uploaded_zip_path != st.session_state.current_file
            or st.session_state.analysis_results is None
        ):
            with st.spinner("🔍 Hunter em ação: Analisando dependências..."):
                try:
                    # Roda a análise pesada APENAS UMA VEZ
                    st.session_state.analysis_results = rodar_dephunter(
                        uploaded_zip_path
                    )
                    st.session_state.current_file = uploaded_zip_path
                    st.toast("Análise concluída!", icon="✅")

                    st.rerun()

                except Exception as e:
                    st.error(f"🚨 Erro crítico no motor: {e}")
                    st.session_state.analysis_results = None

    # --- RENDERIZAÇÃO DAS ABAS ---
    # Só desenha as abas se existir um resultado guardado na memória
    if st.session_state.analysis_results:
        results = st.session_state.analysis_results

        tab1, tab2, tab3, tab4 = st.tabs(
            ["🧟 Zumbis", "👻 Fantasmas", "⏳ Versões", "💾 Exportar"]
        )

        with tab1:
            zombie_view.render(results["zombies"])
        with tab2:
            ghost_view.render(results["ghosts"])
        with tab3:
            outdated_view.render(results["outdated"])
        with tab4:
            export_view.render(results)


if __name__ == "__main__":
    main()
