"""
Module responsible for rendering the project upload interface.

It handles the visual component, manages the Streamlit session state
to avoid redundant uploads, and physically saves the .zip file to disk.
"""

import streamlit as st
from tempfile import NamedTemporaryFile
from os import remove
from os.path import exists
from gui.functions import render_metrics


def render() -> str | None:
    """
    Renders the project upload interface and manages the uploaded zip file lifecycle.

    If a project has already been analyzed, displays a success banner with the
    project name instead of the upload widget. Otherwise, renders the file uploader.
    Saves the uploaded file to a temporary path on disk and stores it in session
    state to avoid redundant uploads across reruns.

    Returns:
        str | None: absolute path to the temporary .zip file on disk,
                    or None if no file has been uploaded yet.
    """
    if st.session_state.get("analysis_results") is not None:
        render_metrics(st.session_state.analysis_results)
        name = st.session_state.get("last_uploaded_name", "Project")
        st.markdown(
            f"""
        <div class="upload-success">
            <i class="fa-solid fa-code"></i>
            <div>
                <div class="upload-success-name">{name}</div>
                <div class="upload-success-msg">Successfully loaded and analyzed!</div>
            </div>
        </div>
        """,
            unsafe_allow_html=True,
        )
        return st.session_state.get("temp_zip_path")

    st.markdown(
        """
    <div class="upload-title">📂 Project Upload</div>
    <div class="upload-subtitle">Select the <code>.zip</code> file containing your Python project</div>
    """,
        unsafe_allow_html=True,
    )

    uploaded_file = st.file_uploader(
        "Drop your .zip here",
        type="zip",
        key=st.session_state.uploader_key,
        label_visibility="collapsed",
    )

    if uploaded_file is not None:
        if (
            "last_uploaded_name" not in st.session_state
            or st.session_state.last_uploaded_name != uploaded_file.name
        ):
            if "temp_zip_path" in st.session_state and exists(
                st.session_state.temp_zip_path
            ):
                try:
                    remove(st.session_state.temp_zip_path)
                except Exception:
                    pass
            with NamedTemporaryFile(delete=False, suffix=".zip") as tmp_file:
                tmp_file.write(uploaded_file.getvalue())
                st.session_state.temp_zip_path = tmp_file.name
                st.session_state.last_uploaded_name = uploaded_file.name
        return st.session_state.temp_zip_path

    return None
