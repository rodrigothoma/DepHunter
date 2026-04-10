"""
Test module for the Upload View using Streamlit AppTest.

Ensures that the upload component renders correctly and respects
the session state (hiding the uploader when an analysis exists).
"""

from streamlit.testing.v1 import AppTest


def test_upload_view_initial_state() -> None:
    """
    Tests the initial state where no analysis exists.
    The file uploader should be visible.
    """
    def app() -> None:
        import streamlit as st
        from gui.upload_view import render

        if "uploader_key" not in st.session_state:
            st.session_state.uploader_key = 0
        
        render()

    at = AppTest.from_function(app)
    at.run()

    assert not at.exception
    assert len(at.subheader) == 1
    assert at.subheader[0].value == "Project Upload"
    assert len(at.file_uploader) == 1


def test_upload_view_with_existing_analysis() -> None:
    """
    Tests the state when an analysis is already in memory.
    The uploader should be hidden, and a success message shown.
    """
    def app() -> None:
        import streamlit as st
        from gui.upload_view import render

        st.session_state.analysis_results = {"status": "done"}
        st.session_state.last_uploaded_name = "AwesomeProject.zip"
        st.session_state.temp_zip_path = "/fake/path/AwesomeProject.zip"
        
        render()

    at = AppTest.from_function(app)
    at.run()

    assert not at.exception
    
    assert len(at.file_uploader) == 0
    
    assert len(at.success) == 1
    assert "AwesomeProject.zip successfully loaded" in at.success[0].value