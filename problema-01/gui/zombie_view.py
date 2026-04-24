"""
Zombie Dependencies GUI Visualization Module.

Renders the Zombie Dependencies tab, displaying enriched package metadata
including release date and package size sourced from PyPI.
"""

import streamlit as st


def render(zombies_list: list[dict]) -> None:
    """
    Renders the Zombie Dependencies tab with enriched PyPI metadata.

    Displays a summary metric, a descriptive info card, and a card grid
    showing each zombie package's name, release date, and size in KB.

    Args:
        zombies_list: List of dictionaries, each containing:
            - 'package' (str): The package name.
            - 'upload_date' (str): ISO 8601 upload timestamp from PyPI, or 'N/A'.
            - 'size_bytes' (int): Package size in bytes from PyPI, or 0.
    """
    total = len(zombies_list)

    col1, col2 = st.columns([1, 3])
    with col1:
        st.metric(label="🧟 Zombies Found", value=total)
    with col2:
        st.markdown(
            """
        <div class="info-card">
            <div class="info-card-label">What are Zombies?</div>
            <div class="info-card-text">Declared in configuration files, but <strong class="red">never imported</strong> in the source code.</div>
        </div>
        """,
            unsafe_allow_html=True,
        )

    st.divider()

    if total == 0:
        st.success("✅ No zombie packages found!")
        return

    st.warning(f"⚠️ {total} package(s) can be safely removed:")

    cols = st.columns(3)
    for i, zombie in enumerate(zombies_list):
        pkg_name = zombie.get("package", "unknown")

        raw_date = zombie.get("upload_date") or "N/A"
        date_str = raw_date[:10] if raw_date != "N/A" else "N/A"
        size_kb = zombie.get("size_bytes", 0) / 1024

        with cols[i % 3]:
            st.markdown(
                f"""
            <div class="zombie-tag" style="padding: 12px; border: 1px solid #334155; border-radius: 8px; margin-bottom: 10px; background-color: #1e293b;">
                <div style="font-size: 1.1rem; font-weight: bold; margin-bottom: 5px;">🧟 <code>{pkg_name}</code></div>
                <div style="font-size: 0.85rem; color: #94a3b8;">📅 Released: {date_str}</div>
                <div style="font-size: 0.85rem; color: #94a3b8;">📦 Size: {size_kb:.2f} KB</div>
            </div>
            """,
                unsafe_allow_html=True,
            )
