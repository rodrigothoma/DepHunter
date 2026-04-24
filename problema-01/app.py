"""
Main entry point for the DepHunter graphical interface.
"""

import streamlit as st
import os
import time

from dephunter import (
    run_ingestion,
    run_parsing,
    run_analysis as core_run_analysis,
)
from gui import (
    upload_view,
    zombie_view,
    ghost_view,
    outdated_view,
    export_view,
    sidebar_view,
)
from gui.progress_view import render_progress
from dephunter.ingestion.decompressor import peek_project_folders
from dephunter.constants import DEMO_ZIP_PATH, DEFAULT_PATHS_TO_IGNORE
from gui.styles import load_css
from gui.functions import render_metrics


def render_header() -> None:
    """Renders the stylized page header."""
    load_css()
    st.markdown(
        """
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.0/css/all.min.css">
    <div class="dh-header">
        <div class="dh-logo">🛡️</div>
        <div>
            <div class="dh-title">Dep<span>Hunter</span></div>
            <div class="dh-subtitle">Static Dependency Analysis Tool</div>
        </div>
        <div class="dh-badge">v1.0</div>
    </div>
    """,
        unsafe_allow_html=True,
    )


def initialize_state() -> None:
    """Initializes the session state variables."""
    if "analysis_results" not in st.session_state:
        st.session_state.analysis_results = None
    if "current_file" not in st.session_state:
        st.session_state.current_file = None
    if "uploader_key" not in st.session_state:
        st.session_state.uploader_key = 0
    if "paths_to_ignore" not in st.session_state:
        st.session_state.paths_to_ignore = DEFAULT_PATHS_TO_IGNORE
    if "hunt_started" not in st.session_state:
        st.session_state.hunt_started = False
    if "use_demo" not in st.session_state:
        st.session_state.use_demo = False


def get_zip_path(demo_mode: bool) -> str | None:
    """Returns the path of the zip file to be analyzed."""
    if demo_mode:
        if os.path.exists(DEMO_ZIP_PATH):
            return DEMO_ZIP_PATH
        st.error(f"❌ Error: File {DEMO_ZIP_PATH} not found in root.")
        return None
    return upload_view.render()


def run_analysis_ui(uploaded_zip_path: str) -> None:
    """Executes the analysis step-by-step with refined visual feedback."""
    is_new_file = uploaded_zip_path != st.session_state.current_file
    has_no_results = st.session_state.analysis_results is None

    if is_new_file or has_no_results:
        progress_placeholder = st.empty()

        try:
            # Initial State
            render_progress(
                progress_placeholder,
                "waiting",
                "waiting",
                "waiting",
                "Dependency Hunt Starting...",
            )

            # --- PHASE 1 ---
            render_progress(
                progress_placeholder,
                "active",
                "waiting",
                "waiting",
                "Dependency Hunt in Progress...",
            )
            categorized_files = run_ingestion(
                uploaded_zip_path,
                custom_paths_to_ignore=st.session_state.paths_to_ignore,
            )
            time.sleep(0.3)

            # --- PHASE 2 ---
            render_progress(
                progress_placeholder,
                "done",
                "active",
                "waiting",
                "Dependency Hunt in Progress...",
            )
            extracted_data = run_parsing(categorized_files)
            time.sleep(0.3)

            # --- PHASE 3 ---
            render_progress(
                progress_placeholder,
                "done",
                "done",
                "active",
                "Dependency Hunt in Progress...",
            )
            results = core_run_analysis(
                project_name=extracted_data.get("project_name", "unknown_project"),
                declared_dependencies_list=extracted_data["declared_deps"],
                installed_versions_dict=extracted_data["installed_versions"],
                used_dependencies_raw=extracted_data["raw_imports"],
                import_map=extracted_data["import_map"],
                dynamic_local_modules=extracted_data.get(
                    "dynamic_local_modules", set()
                ),
            )
            results["shadowed_modules"] = list(
                extracted_data.get("shadowed_modules", set())
            )
            time.sleep(0.3)

            # --- COMPLETED ---
            render_progress(
                progress_placeholder,
                "done",
                "done",
                "done",
                "Hunt Complete — All Phases Finished",
            )

            st.session_state.analysis_results = results
            st.session_state.current_file = uploaded_zip_path
            time.sleep(0.8)
            st.rerun()

        except Exception as e:
            progress_placeholder.empty()
            st.error(f"Critical Engine Failure: {e}")
            st.session_state.analysis_results = None


def render_tabs(results: dict) -> None:
    """Renders metrics, alerts, and analysis results."""
    render_metrics(results)
    st.markdown("<br>", unsafe_allow_html=True)

    shadows = results.get("shadowed_modules", [])
    if shadows:
        for shadow in shadows:
            st.warning(
                f"**Module Shadowing Detected:** You have a local file or directory named `{shadow}` that is blocking a PyPI package with the same name!",
                icon="⚠️",
            )

    tab1, tab2, tab3, tab4 = st.tabs(
        ["🧟 Zombies", "👻 Ghosts", "⏳ Outdated", "💾 Export"]
    )
    with tab1:
        zombie_view.render(results["zombies"])
    with tab2:
        ghost_view.render(results["ghosts"])
    with tab3:
        outdated_view.render(results["outdated"])
    with tab4:
        export_view.render(results)


def main():
    """Main function that orchestrates the graphical interface."""
    st.set_page_config(page_title="DepHunter", page_icon="🛡️", layout="wide")
    render_header()
    initialize_state()

    demo_mode = sidebar_view.render()

    if demo_mode:
        for key in [
            "analysis_results",
            "current_file",
            "last_uploaded_name",
            "temp_zip_path",
            "hunt_started",
        ]:
            st.session_state.pop(key, None)
        st.session_state.use_demo = True
        st.rerun()

    # Resolve which zip to use
    if st.session_state.analysis_results is not None:
        uploaded_zip_path = st.session_state.current_file
    elif st.session_state.get("use_demo"):
        uploaded_zip_path = get_zip_path(demo_mode=True)
    else:
        uploaded_zip_path = get_zip_path(demo_mode=False)

    if uploaded_zip_path:
        is_new_file = uploaded_zip_path != st.session_state.current_file
        has_no_results = st.session_state.analysis_results is None

        if is_new_file or has_no_results:
            if not st.session_state.hunt_started:
                config_placeholder = st.empty()

                with config_placeholder.container():
                    st.markdown("---")
                    st.markdown("### ⚙️ Analysis Configuration")

                    project_folders = peek_project_folders(uploaded_zip_path)

                    if project_folders:
                        st.write(
                            "We peeked inside your ZIP. Select the folders the engine should ignore:"
                        )
                        pre_selected = [
                            p for p in project_folders if p in DEFAULT_PATHS_TO_IGNORE
                        ]
                        ignored = st.multiselect(
                            "Directories to exclude (e.g., tests, docs, venvs):",
                            options=project_folders,
                            default=pre_selected,
                        )
                        st.session_state.paths_to_ignore = ignored
                    else:
                        st.warning(
                            "Could not preview folders. Default filters will be applied."
                        )

                    st.markdown("<br>", unsafe_allow_html=True)

                    if st.button(
                        "Start Dependency Hunt",
                        type="primary",
                        use_container_width=True,
                    ):
                        st.session_state.hunt_started = True
                        st.rerun()
            else:
                run_analysis_ui(uploaded_zip_path)
        else:
            st.session_state.hunt_started = False
            st.session_state.use_demo = False
            render_tabs(st.session_state.analysis_results)


if __name__ == "__main__":
    main()
