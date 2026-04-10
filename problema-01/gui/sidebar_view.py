"""
Sidebar View Module.
Responsible for user settings, project information, and controls.
"""

import streamlit as st

from dephunter.constants import DEFAULT_PATHS_TO_IGNORE


def render() -> bool:
    """
    Renders the sidebar and returns the Demo Mode status.
    """
    with st.sidebar:
        st.header("⚙️ Main Menu")

        # 1. SETTINGS TAB
        with st.expander("🛠️ Analysis Settings", expanded=False):
            st.write("Define the folders the engine should ignore:")

            filter_mode = st.radio(
                "Filter Mode:", options=["Default", "Custom"], horizontal=True
            )

            if filter_mode == "Default":
                st.session_state.paths_to_ignore = DEFAULT_PATHS_TO_IGNORE.copy()
                st.info(f"Fixed: {', '.join(DEFAULT_PATHS_TO_IGNORE)}")
            else:
                text_folders = st.text_input(
                    "Ignored directories (comma-separated):",
                    value=", ".join(st.session_state.paths_to_ignore),
                )

                if text_folders:
                    st.session_state.paths_to_ignore = [
                        p.strip() for p in text_folders.split(",") if p.strip()
                    ]

            st.caption(
                "Folders like tests and virtual environments often generate false positives."
            )

        # 2. ABOUT TAB
        with st.expander("ℹ️ About DepHunter", expanded=False):
            st.markdown(
                """
            **DepHunter** is a static analysis tool focused on maintaining the health of Python projects.
            
            **Features:**
            - 🧟 Zombie package hunting
            - 👻 Ghost package detection
            - ⏳ PyPI updates verification
            
            Developed by: **Group 02 - RP III**
            """
            )

        st.markdown("---")
        st.subheader("🖥️ Controls")

        demo_mode = st.button("🚀 Start Demo Analysis", use_container_width=True)

        # Reset Button
        if st.session_state.analysis_results is not None:
            if st.button("🔄 Analyze New Project", use_container_width=True):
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
