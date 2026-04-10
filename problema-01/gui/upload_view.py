"""
Module responsible for rendering the project upload interface.

It handles the visual component, manages the Streamlit session state 
to avoid redundant uploads, and physically saves the .zip file to disk.
"""

import streamlit as st
from tempfile import NamedTemporaryFile
from os import remove
from os.path import exists


def render() -> str | None:
    """
    Renders the upload component and temporarily saves the file to disk.

    Returns:
        str | None: The absolute path of the saved .zip file, 
                    or None if no file has been uploaded yet.
    """
    if st.session_state.get("analysis_results") is not None:
        project_name = st.session_state.get("last_uploaded_name", "Project")
        st.success(f"📦 {project_name} successfully loaded and analyzed!")

        return st.session_state.get("temp_zip_path")

    st.subheader("Project Upload")
    uploaded_file = st.file_uploader(
        "Select the .zip file for analysis",
        type="zip",
        key=st.session_state.uploader_key,
    )

    if uploaded_file is not None:
        if (
            "last_uploaded_name" not in st.session_state
            or st.session_state.last_uploaded_name != uploaded_file.name
        ):
            if "temp_zip_path" in st.session_state and exists(st.session_state.temp_zip_path):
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