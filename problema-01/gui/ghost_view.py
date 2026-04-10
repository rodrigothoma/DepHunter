"""
Module responsible for rendering the Ghost Dependencies view.
"""

import streamlit as st


def render(ghosts_dict: dict[str, list[str]]):
    """
    Renders the ghost dependencies tab in the interface.
    
    Args:
        ghosts_dict (dict): Dictionary in the format { "package_name": ["file1.py", "file2.py"] }
    """
    st.subheader("👻 Ghost Dependencies")
    st.markdown(
        "Packages that are being **imported and used in the code**, "
        "but **WERE NOT declared** in the configuration files (e.g., `pyproject.toml` or `requirements.txt`)."
    )
    st.divider() 

    if not ghosts_dict:
        st.success("✅ Excellent! No ghost dependencies were found in your project. All imports are correctly declared.")
        return 

    st.error(f"🚨 Attention: **{len(ghosts_dict)}** ghost packages were found that may break the project on other machines!")

    for ghost_package, files_list in ghosts_dict.items():
        with st.expander(f"📦 {ghost_package}"):
            st.markdown("**Files where this package was imported:**")
            
            for file_path in files_list:
                st.code(file_path, language="text")