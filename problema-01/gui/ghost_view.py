"""
Module responsible for rendering the Ghost Dependencies view.
"""

import streamlit as st


def render(ghosts_dict: dict[str, list[str]]) -> None:
    """
    Renders the Ghost Dependencies tab with found packages and their file locations.

    Displays a counter of ghost packages found, an explanation card, and for each
    ghost package an expandable list of files where it was imported.

    Args:
        ghosts_dict: dictionary where keys are package names and values are
                     lists of file paths where the package was imported.
    """
    total = len(ghosts_dict)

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
            <div class="info-card-text">Packages <strong class="purple">imported in code</strong> but never declared in config files.</div>
        </div>
        """,
            unsafe_allow_html=True,
        )

    st.divider()

    if not ghosts_dict:
        st.success("✅ No ghost dependencies found!")
        return

    st.error(f"🚨 {total} ghost package(s) detected!")

    for package, files in ghosts_dict.items():
        with st.expander(f"📦 {package} — {len(files)} file(s)"):
            for f in files:
                st.markdown(
                    f'<div class="ghost-tag"><span>👻</span><code>{f}</code></div>',
                    unsafe_allow_html=True,
                )
