"""
GUI Module for Outdated Packages Visualization.
"""

import streamlit as st


def render(outdated_list: list) -> None:
    """
    Renders the Streamlit interface to display outdated dependencies.
    """
    st.subheader("⚠️ Outdated Dependencies Analysis")
    st.write("Project packages with newer versions available on PyPI.")

    if not outdated_list:
        st.success("✅ Congratulations! All dependencies are up to date.")
        return

    # Categories
    outdated_items = [r for r in outdated_list if r.get("status") == "outdated"]
    not_found_items = [r for r in outdated_list if r.get("status") == "not_found"]
    error_items = [r for r in outdated_list if r.get("status") == "connection_error"]

    if outdated_items:
        # Removes the 'status' key so it doesn't show up as an ugly column in the UI table
        clean_table = [
            {k: v for k, v in item.items() if k != "status"} for item in outdated_items
        ]
        st.dataframe(clean_table, width="stretch")


    if not_found_items:
        st.warning(
            f"Could not find {len(not_found_items)} package(s) on PyPI for verification."
        )

    if error_items:
        st.error(
            f"Connection error while checking {len(error_items)} package(s) on PyPI."
        )
