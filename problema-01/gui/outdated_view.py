"""
GUI Module for Outdated Packages Visualization.
"""

import streamlit as st


def render(outdated_list: list) -> None:
    """
    Renders the Outdated Dependencies tab with version comparison and status details.

    Separates packages into three categories: outdated (newer version available),
    not found on PyPI, and connection errors. Displays a counter, an explanation
    card, a version comparison table, and expandable sections for warnings and errors.

    Args:
        outdated_list: list of dictionaries containing package version information,
                       where each dict has keys 'package', 'current_version',
                       'latest_version', 'upload_date' and 'status'
                       ('outdated', 'not_found' or 'connection_error').
    """
    outdated_items = [r for r in outdated_list if r.get("status") == "outdated"]
    not_found_items = [r for r in outdated_list if r.get("status") == "not_found"]
    error_items = [r for r in outdated_list if r.get("status") == "connection_error"]

    col1, col2 = st.columns([1, 3])
    with col1:
        st.markdown(
            f"""
        <div class="info-card" style="text-align:center">
            <div class="info-card-label">
                <i class="fa-solid fa-hourglass"></i> Outdated Found
            </div>
            <div style="font-size:2.5rem;font-weight:700;color:#e2e8f0">{len(outdated_items)}</div>
        </div>
        """,
            unsafe_allow_html=True,
        )
    with col2:
        st.markdown(
            """
        <div class="info-card">
            <div class="info-card-label">What are Outdated?</div>
            <div class="info-card-text">Packages with <strong class="yellow">newer versions on PyPI</strong>. Update for bug fixes and security patches.</div>
        </div>
        """,
            unsafe_allow_html=True,
        )

    st.divider()

    if not outdated_list:
        st.success("✅ All dependencies are up to date!")
        return

    if outdated_items:
        for item in outdated_items:
            st.markdown(
                f"""<div class="outdated-tag">
                    <div><span>⏳</span> <code>{item['package']}</code></div>
                    <div class="outdated-tag-version">
                        {item.get('current_version', '?')} → <span>{item.get('latest_version', '?')}</span>
                    </div>
                </div>""",
                unsafe_allow_html=True,
            )

    if not_found_items:
        with st.expander(f"⚠️ {len(not_found_items)} not found on PyPI"):
            for item in not_found_items:
                st.markdown(f"- `{item.get('package', 'unknown')}`")

    if error_items:
        with st.expander(f"❌ {len(error_items)} connection error(s)"):
            for item in error_items:
                st.markdown(f"- `{item.get('package', 'unknown')}`")
