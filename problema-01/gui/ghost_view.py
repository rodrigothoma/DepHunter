"""
Ghost Dependencies GUI Visualization Module.

Renders the Ghost Dependencies tab, displaying enriched package metadata
including release date, package size, and the files where each ghost is imported.
"""

import streamlit as st


def render(ghosts_list: list[dict]) -> None:
    """
    Renders the Ghost Dependencies tab with enriched PyPI metadata and file paths.

    Displays a summary card, a descriptive info card, and an expandable entry
    for each ghost package showing its release date, size, and import locations.

    Args:
        ghosts_list: List of dictionaries, each containing:
            - 'package' (str): The package name.
            - 'files' (list[str]): File paths where the package is imported.
            - 'upload_date' (str): ISO 8601 upload timestamp from PyPI, or 'N/A'.
            - 'size_bytes' (int): Package size in bytes from PyPI, or 0.
    """
    total = len(ghosts_list)

    col1, col2 = st.columns([1, 3])
    with col1:
        st.markdown(
            f"""
        <div class="info-card" style="text-align:center">
            <div class="info-card-label">
                <i class="fa-solid fa-ghost"></i> Ghosts Found
            </div>
            <div style="font-size:2.5rem;font-weight:700;color:#e2e8f0">{total}</div>
        </div>
        """,
            unsafe_allow_html=True,
        )
    with col2:
        st.markdown(
            """
        <div class="info-card">
            <div class="info-card-label">What are Ghosts?</div>
            <div class="info-card-text">Packages <strong class="purple">imported in the code</strong>, but not declared in any configuration file.</div>
        </div>
        """,
            unsafe_allow_html=True,
        )

    st.divider()

    if not ghosts_list:
        st.success("✅ No ghost dependencies found!")
        return

    st.error(f"🚨 {total} ghost package(s) detected!")

    for ghost in ghosts_list:
        pkg_name = ghost.get("package", "unknown")
        files = ghost.get("files", [])

        raw_date = ghost.get("upload_date") or "N/A"
        date_str = raw_date[:10] if raw_date != "N/A" else "N/A"
        size_kb = ghost.get("size_bytes", 0) / 1024

        expander_title = f"📦 {pkg_name} — {len(files)} file(s) | 📅 {date_str} | 📏 {size_kb:.2f} KB"

        with st.expander(expander_title):
            st.info(
                f"**PyPI data:** Latest version released on {date_str}, approximately {size_kb:.2f} KB."
            )
            st.write("**Where this package is imported:**")
            for f in files:
                st.markdown(
                    f'<div class="ghost-filepath">📄 {f}</div>', unsafe_allow_html=True
                )
