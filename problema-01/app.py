"""app.py
Ponto de entrada da interface gráfica do DepHunter.
"""

import streamlit as st
import os
from main import run_dephunter
from gui import (
    upload_view,
    zombie_view,
    ghost_view,
    outdated_view,
    export_view,
    sidebar_view,
)
from dephunter.constants import DEMO_ZIP_PATH, DEFAULT_PATHS_TO_IGNORE
from gui.styles import load_css


def render_header() -> None:
    """Renderiza o cabeçalho estilizado da página."""
    load_css()
    st.markdown(
        """
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.0/css/all.min.css">
    <div class="dh-header">
        <div class="dh-logo">🛡️</div>
        <div>
            <div class="dh-title">Dep<span>Hunter</span></div>
            <div class="dh-subtitle">Static Dependency Analysis Tool</div>
        </div>
        <div class="dh-badge">v1.0 · Python</div>
    </div>
    """,
        unsafe_allow_html=True,
    )


def initialize_state() -> None:
    """Inicializa as variáveis de estado da sessão."""
    if "analysis_results" not in st.session_state:
        st.session_state.analysis_results = None
    if "current_file" not in st.session_state:
        st.session_state.current_file = None
    if "uploader_key" not in st.session_state:
        st.session_state.uploader_key = 0
    if "paths_to_ignore" not in st.session_state:
        st.session_state.paths_to_ignore = DEFAULT_PATHS_TO_IGNORE


def get_zip_path(demo_mode: bool) -> str | None:
    """
    Retorna o caminho do arquivo zip a ser analisado.

    Args:
        demo_mode: se True, usa o arquivo de demonstração.

    Returns:
        str | None: caminho do arquivo zip ou None se não encontrado.
    """
    if demo_mode:
        if os.path.exists(DEMO_ZIP_PATH):
            return DEMO_ZIP_PATH
        st.error(f"❌ Error: File {DEMO_ZIP_PATH} not found in root.")
        return None
    return upload_view.render()


def run_analysis(uploaded_zip_path: str) -> None:
    """
    Executa a análise de dependências se o arquivo mudou ou não foi analisado.

    Args:
        uploaded_zip_path: caminho do arquivo zip a ser analisado.
    """
    arquivo_novo = uploaded_zip_path != st.session_state.current_file
    sem_resultado = st.session_state.analysis_results is None

    if arquivo_novo or sem_resultado:
        with st.spinner("🔍 Hunter in action: Analyzing dependencies..."):
            try:
                st.session_state.analysis_results = run_dephunter(
                    zip_path=uploaded_zip_path,
                    custom_paths_to_ignore=st.session_state.paths_to_ignore,
                )
                st.session_state.current_file = uploaded_zip_path
                st.toast("Analysis completed successfully!", icon="✅")
                st.rerun()
            except Exception as e:
                st.error(f"🚨 Critical engine error: {e}")
                st.session_state.analysis_results = None


def render_tabs(results: dict) -> None:
    """
    Renderiza as abas com os resultados da análise.

    Args:
        results: dicionário com os resultados da análise.
    """
    tab1, tab2, tab3, tab4 = st.tabs(
        ["🧟 Zombies", "👻 Ghosts", "⏳ Outdated", "💾 Export"]
    )
    with tab1:
        zombie_view.render(results["zombies"])
    with tab2:
        ghost_view.render(results["ghosts"])
    with tab3:
        outdated_view.render(results["outdated"])
    with tab4:
        export_view.render(results)


def main():
    """Função principal que orquestra a interface gráfica."""
    st.set_page_config(page_title="DepHunter", page_icon="🛡️", layout="wide")
    render_header()
    initialize_state()

    demo_mode = sidebar_view.render()
    uploaded_zip_path = get_zip_path(demo_mode)

    if uploaded_zip_path:
        run_analysis(uploaded_zip_path)

    if st.session_state.analysis_results:
        results = st.session_state.analysis_results

        shadows = results.get("shadowed_modules", [])
        if shadows:
            for shadow in shadows:
                st.warning(
                    f"**Module Shadowing Detectado:** Você tem um arquivo/pasta local chamado `{shadow}` que está a bloquear um pacote PyPI!",
                    icon="⚠️",
                )

        render_tabs(results)


if __name__ == "__main__":
    main()
