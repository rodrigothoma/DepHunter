"""
GUI Module for Outdated Packages Visualization.
"""
import streamlit as st

def render(outdated_list: list) -> None:
    """
    Renders the Streamlit interface to display outdated dependencies.
    """
    st.subheader("⚠️ Outdated Dependencies Analysis")
    st.write(
        "Project packages with newer versions available on PyPI."
    )

    if not outdated_list:
        st.success("✅ Congratulations! All dependencies are up to date.")
        return

    outdated_items = [r for r in outdated_list if r.get("status") != "not_found"]
    not_found_items = [r for r in outdated_list if r.get("status") == "not_found"]

    if outdated_items:
        st.dataframe(outdated_items, width="stretch")


    if not_found_items:
        st.warning(
            f"Could not find {len(not_found_items)} package(s) on PyPI for verification."
        )