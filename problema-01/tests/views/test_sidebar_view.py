"""
Test module for the Sidebar View using Streamlit AppTest.

Ensures that the configuration panel, project information, and
control buttons render correctly and respond to user interaction.
"""

from streamlit.testing.v1 import AppTest


def test_sidebar_rendering_and_interaction() -> None:
    """
    Tests the basic rendering of the sidebar and the behavior of the filter mode toggle.
    """

    def sidebar_app() -> None:
        import streamlit as st
        from gui.sidebar_view import render

        # Simula o estado inicial necessário para a sidebar
        if "paths_to_ignore" not in st.session_state:
            st.session_state.paths_to_ignore = ["tests", "docs", ".venv", "__pycache__"]
        if "analysis_results" not in st.session_state:
            st.session_state.analysis_results = None

        render()

    at = AppTest.from_function(sidebar_app)
    at.run()

    # 1. Verifica se renderizou sem erros
    assert not at.exception

    # 2. Verifica a existência dos componentes principais na sidebar
    # O Streamlit trata elementos na sidebar um pouco diferente,
    # mas expanders e headers geralmente são acessíveis globalmente no teste.
    assert len(at.header) > 0
    assert "⚙️ Main Menu" in at.header[0].value

    assert len(at.expander) >= 2
    assert at.expander[0].label == "🛠️ Analysis Settings"
    assert at.expander[1].label == "ℹ️ About DepHunter"

    # 3. Testa a interação com o Radio Button (Default vs Custom)
    assert len(at.radio) > 0
    radio_widget = at.radio[0]
    assert radio_widget.label == "Filter Mode:"

    # O valor padrão deve ser "Default" e mostrar uma mensagem info
    assert radio_widget.value == "Default"
    assert len(at.info) > 0
    assert "Fixed:" in at.info[0].value

    # Simula o usuário clicando na opção "Custom"
    radio_widget.set_value("Custom").run()

    # Após rodar com "Custom", o campo de texto deve aparecer
    assert len(at.text_input) > 0
    assert at.text_input[0].label == "Ignored directories (comma-separated):"
