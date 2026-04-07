import streamlit as st
import os
from main import rodar_dephunter
from gui import upload_view, zombie_view, ghost_view, outdated_view, export_view


def main():
    # 1. Configuração da Página (Título na aba do navegador)
    st.set_page_config(page_title="DepHunter", page_icon="🛡️", layout="wide")

    # --- ESTILIZAÇÃO CUSTOMIZADA (CSS) ---
    st.markdown(
        """
        <style>
        .main-title {
            font-size: 50px;
            font-weight: 800;
            color: #FF4B4B; /* Vermelho Hunter */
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

    # --- BARRA LATERAL ---
    with st.sidebar:
        st.header("⚙️ Painel de Controle")
        demo_mode = st.checkbox(
            "Ativar Modo de Demonstração",
            help="Usa o projeto_fake_2.zip para teste rápido.",
        )

        if demo_mode:
            st.info(
                "🚀 **Modo Demo Ativo**\n\nIgnorando upload externo e carregando banco de dados de teste."
            )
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
        # Só mostra o componente de upload se NÃO for modo demo
        uploaded_zip_path = upload_view.render()

    # --- EXECUÇÃO DO MOTOR ---
    if uploaded_zip_path:
        with st.spinner("🔍 Hunter em ação: Analisando dependências..."):
            try:
                # O motor precisa dar return relatorio no final!
                results = rodar_dephunter(uploaded_zip_path)

                st.toast("Análise concluída!", icon="✅")

                # --- ABAS ESTILIZADAS ---
                # Usando ícones mais limpos e sem o texto gigante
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

            except Exception as e:
                st.error(f"🚨 Erro crítico no motor: {e}")
            
            finally:
                # --- LIXEIRA ---
                # Garante que o .zip temporário seja apagado do disco (mas não apaga o arquivo do modo demo)
                if not demo_mode and os.path.exists(uploaded_zip_path):
                    os.remove(uploaded_zip_path)


if __name__ == "__main__":
    main()
