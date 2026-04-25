"""
Sidebar View Module.
Responsible for user settings, project information, and controls.
"""

import streamlit as st


def render() -> bool:
    """
    Renders the sidebar with project information and controls.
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

        with st.expander("About DepHunter", expanded=False):
            st.markdown(
                """
            **DepHunter** is a static analysis tool focused on maintaining the health of Python projects.
            
            **Features:**
            - **Zombie** — Declared but never imported? We find them!
            - **Ghosts** — Imported but missing from config? We hunt them!
            - **Outdated** — Newer versions on PyPI? We check them!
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

        if (
            st.session_state.get("analysis_results") is None
            and not st.session_state.get("current_file")
            and not st.session_state.get("use_demo")
        ):
            demo_mode = st.button("Start Demo Analysis")
        else:
            demo_mode = False
        
        if st.session_state.get("use_demo") and st.session_state.get("analysis_results") is None:
            if st.button("❌ Cancel Demo", type="secondary"):
                st.session_state.pop("use_demo", None)
                st.rerun()

        if st.session_state.get("analysis_results") is not None:
            if st.button("🔄 Analyze New Project", type="primary"):
                keys_to_clear = [
                    "analysis_results",
                    "current_file",
                    "last_uploaded_name",
                    "temp_zip_path",
                    "use_demo",               
                    "analysis_started",       
                    "paths_to_ignore",        
                    "selected_dirs"           
                ]
                
                for key in keys_to_clear:
                    st.session_state.pop(key, None)
                
                if "uploader_key" in st.session_state:
                    st.session_state.uploader_key += 1
                
                st.rerun()

        return demo_mode
