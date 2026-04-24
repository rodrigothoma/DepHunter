"""
Sidebar View Module.
Responsible for user settings, project information, and controls.
"""

import streamlit as st
from dephunter.constants import DEFAULT_PATHS_TO_IGNORE


def render() -> bool:
    """
    Renders the sidebar with settings, controls, and project information.

    Displays:
        - Logo and project branding
        - Analysis settings with folder ignore options
        - About DepHunter information
        - Demo mode and new project controls

    Returns:
        bool: True if the user clicked 'Start Demo Analysis', False otherwise.
    """

    with st.sidebar:
        st.markdown(
            """
        <div class="sidebar-logo">
            <div style="font-size:2rem">🛡️</div>
            <div class="sidebar-logo-text">Dep<span>Hunter</span></div>
            <div class="sidebar-version">Group 02 · RP III</div>
        </div>
        """,
            unsafe_allow_html=True,
        )

        st.divider()
        st.markdown(
            f"""
        <div class="sidebar-section" style="display:flex;align-items:center;gap:0.5rem">
                <i class="fa-solid fa-gear"></i> 
                Main Menu
        </div>
        """,
            unsafe_allow_html=True,
        )

        with st.expander("Analysis Settings", expanded=False):
            st.write("Select folders the engine should ignore:")
            all_options = list(DEFAULT_PATHS_TO_IGNORE)
            selected = []
            for folder in all_options:
                checked = st.checkbox(
                    folder,
                    value=folder in st.session_state.paths_to_ignore,
                    key=f"ignore_{folder}",
                )
                if checked:
                    selected.append(folder)
            # Campo para adicionar pasta customizada
            custom = st.text_input(
                "Add custom folder:",
                placeholder="ex: my_folder",
                key="custom_ignore_input",
            )
            if custom and custom.strip() not in selected:
                selected.append(custom.strip())
            st.session_state.paths_to_ignore = selected
            st.caption("Folders like tests and venvs often generate false positives.")

        with st.expander("About DepHunter", expanded=False):
            st.markdown(
                """
            **DepHunter** is a static analysis tool focused on maintaining the health of Python projects.
            **Features:**
            - **Zombie** — is a package declared but never imported? DepHunter finds these zombies!
            - **Ghosts** — is a package imported in code but missing from config files? DepHunter hunts these ghosts!
            - **Outdated** — are there newer versions of your dependencies? DepHunter checks for outdated packages from PyPI!
            """
            )

        st.divider()
        st.markdown(
            f"""
        <div class="sidebar-section" style="display:flex;align-items:center;gap:0.5rem">
                <i class="fa-solid fa-desktop"></i> 
                Controls
        </div>
        """,
            unsafe_allow_html=True,
        )

        demo_mode = st.button("🚀 Start Demo Analysis")

        if st.session_state.get("analysis_results") is not None:
            if st.button("🔄 Analyze New Project"):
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
