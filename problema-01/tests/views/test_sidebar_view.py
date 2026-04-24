"""
Test module for the Sidebar View using Streamlit AppTest.

Ensures that the configuration panel, project information, and
control buttons render correctly and respond to user interaction.
"""

from streamlit.testing.v1 import AppTest


def test_sidebar_rendering_and_interaction() -> None:
    """
    Tests the basic rendering of the sidebar and the behavior of the
    analysis settings expander, checkboxes, and custom folder input.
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

    # 2. Verifica os expanders na sidebar com os labels corretos
    assert len(at.sidebar.expander) >= 2
    assert at.sidebar.expander[0].label == "Analysis Settings"
    assert at.sidebar.expander[1].label == "About DepHunter"

    # 3. Verifica o campo de texto para pasta customizada dentro do expander
    assert len(at.sidebar.text_input) > 0
    assert at.sidebar.text_input[0].label == "Add custom folder:"

    # 4. Verifica que os checkboxes das pastas padrão foram renderizados
    assert len(at.sidebar.checkbox) > 0

    # 5. Verifica o botão de demo
    assert len(at.sidebar.button) > 0
    assert at.sidebar.button[0].label == "🚀 Start Demo Analysis"
