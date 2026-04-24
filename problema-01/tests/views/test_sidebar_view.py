"""
Test module for the Sidebar View using Streamlit AppTest.

Ensures that the project information and control buttons
render correctly and respond to user interaction.
"""

from streamlit.testing.v1 import AppTest


def test_sidebar_rendering_and_interaction() -> None:
    """
<<<<<<< HEAD
    Tests the basic rendering of the sidebar and the behavior of the
    about expander and buttons.
=======
    Tests the basic rendering of the sidebar components and the demo button.
>>>>>>> b8406eeec8ce3d1f603044c36a2f55e9f839a01f
    """

    def sidebar_app() -> None:
        import streamlit as st
        from gui.sidebar_view import render

        # Setup minimal state required for the sidebar to render
        if "analysis_results" not in st.session_state:
            st.session_state.analysis_results = None
        if "current_file" not in st.session_state:
            st.session_state.current_file = None
        if "use_demo" not in st.session_state:
            st.session_state.use_demo = False

        render()

    at = AppTest.from_function(sidebar_app)
    at.run()

    # 1. Check if it rendered without errors
    assert not at.exception

<<<<<<< HEAD
    # 2. Check the expander in the sidebar with the correct label
    assert len(at.sidebar.expander) >= 1
    assert at.sidebar.expander[0].label == "About DepHunter"

    # 3. Check that there are no custom folder inputs or checkboxes anymore (SRP applied)
    assert len(at.sidebar.text_input) == 0
    assert len(at.sidebar.checkbox) == 0

    # 4. Check the demo button
=======
    # 2. Verifica o expander existente
    assert len(at.sidebar.expander) == 1
    assert at.sidebar.expander[0].label == "About DepHunter"

    # 3. Verifica o botão de demo (só aparece quando não há análise em andamento)
>>>>>>> b8406eeec8ce3d1f603044c36a2f55e9f839a01f
    assert len(at.sidebar.button) > 0
    assert at.sidebar.button[0].label == "Start Demo Analysis"
