"""
Test module for the Sidebar View using Streamlit AppTest.

Ensures that the configuration panel, project information, and
control buttons render correctly and respond to user interaction.
"""

from streamlit.testing.v1 import AppTest


def test_sidebar_rendering_and_interaction() -> None:
    """
    Tests the basic rendering of the sidebar components and the demo button.
    """

    def sidebar_app() -> None:
        import streamlit as st
        from gui.sidebar_view import render

        if "paths_to_ignore" not in st.session_state:
            st.session_state.paths_to_ignore = ["tests", "docs", ".venv", "__pycache__"]
        if "analysis_results" not in st.session_state:
            st.session_state.analysis_results = None

        render()

    at = AppTest.from_function(sidebar_app)
    at.run()

    # 1. Verifica se renderizou sem erros
    assert not at.exception

    # 2. Verifica o expander existente
    assert len(at.sidebar.expander) == 1
    assert at.sidebar.expander[0].label == "About DepHunter"

    # 3. Verifica o botão de demo (só aparece quando não há análise em andamento)
    assert len(at.sidebar.button) > 0
    assert at.sidebar.button[0].label == "Start Demo Analysis"
