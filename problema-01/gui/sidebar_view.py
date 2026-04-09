"""
Módulo de Visualização da Barra Lateral (Sidebar).
Responsável pelas configurações do usuário, informações do projeto e controles.
"""

import streamlit as st

from dephunter.constants import DEFAULT_PATHS_TO_IGNORE


def render() -> bool:
    """
    Renderiza a barra lateral e retorna o status do Modo Demo.
    """
    with st.sidebar:
        st.header("⚙️ Menu Principal")

        # 1. ABA DE CONFIGURAÇÕES
        with st.expander("🛠️ Configurações da Análise", expanded=False):
            st.write("Defina as pastas que o motor deve ignorar:")

            modo_filtro = st.radio(
                "Modo de Filtro:", options=["Padrão", "Personalizado"], horizontal=True
            )

            if modo_filtro == "Padrão":
                st.session_state.paths_to_ignore = DEFAULT_PATHS_TO_IGNORE.copy()
                st.info(f"Fixado: {', '.join(DEFAULT_PATHS_TO_IGNORE)}")
            else:
                texto_pastas = st.text_input(
                    "Diretórios ignorados (separados por vírgula):",
                    value=", ".join(st.session_state.paths_to_ignore),
                )

                if texto_pastas:
                    st.session_state.paths_to_ignore = [
                        p.strip() for p in texto_pastas.split(",") if p.strip()
                    ]

            st.caption(
                "Pastas como testes e ambientes virtuais costumam gerar falsos positivos."
            )

        # 2. ABA SOBRE O PROJETO
        with st.expander("ℹ️ Sobre o DepHunter", expanded=False):
            st.markdown(
                """
            **DepHunter** é uma ferramenta de análise estática focada em manter a saúde de projetos Python.
            
            **Funcionalidades:**
            - 🧟 Caça de pacotes Zumbis
            - 👻 Detecção de pacotes Fantasmas
            - ⏳ Verificação de atualizações no PyPI
            
            Desenvolvido por: **Grupo 02 - RP III**
            """
            )

        st.markdown("---")
        st.subheader("🖥️ Comandos")

        demo_mode = st.button(
            "🚀 Iniciar Análise de Demonstração", use_container_width=True
        )

        # Botão de Reset
        if st.session_state.analysis_results is not None:
            if st.button("🔄 Analisar Novo Projeto", use_container_width=True):
                for key in [
                    "analysis_results",
                    "current_file",
                    "last_uploaded_name",
                    "temp_zip_path",
                ]:
                    st.session_state.pop(key, None)
                st.session_state.uploader_key += 1
                st.rerun()

        return demo_mode
