import streamlit as st


def render_metrics(results: dict) -> None:
    """
    Render the metrics for the analysis results.

    Args:
        results (dict) - The analysis results containing the lists of zombies, ghosts, and outdated dependencies.

    """
    col_info1, col_info2, col_info3 = st.columns(3)
    with col_info1:
        st.metric("🧟 Zombies", len(results["zombies"]))
    with col_info2:
        st.metric("👻 Ghosts", len(results["ghosts"]))
    with col_info3:
        st.metric("⏳ Outdated", len(results["outdated"]))
