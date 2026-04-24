"""
Zombie Packages GUI View Module.

Responsible for providing the web interface via Streamlit, receiving the
project upload (.zip), and orchestrating calls to DepHunter's Ingestion,
Parsing, and Analysis pipelines.
"""

import streamlit as st
import sys
from pathlib import Path

# Because Streamlit executes scripts in an isolated context,
# the project root was injected into sys.path to ensure the interpreter
# finds internal packages (dephunter) without throwing an error.
root_path = str(Path(__file__).parent.parent.resolve())
if root_path not in sys.path:
    sys.path.insert(0, root_path)


def render(zombies_list: list[str]) -> None:
    """
    Renders the Zombie Dependencies tab with found packages displayed as visual tags.

    Displays a counter metric, an explanation card, and for each zombie package
    a styled tag card arranged in a 3-column grid layout.

    Args:
        zombies_list: list of package names that are declared in config files
                      but never imported in the source code.
    """
    total = len(zombies_list)

    col1, col2 = st.columns([1, 3])
    with col1:
        st.markdown(
            f"""
            <div class="info-card" style="text-align:center">
                <div class="info-card-label">
                    <i class="fa-solid fa-biohazard"></i> Zombies Found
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
            <div class="info-card-label">What are Zombies?</div>
            <div class="info-card-text">Declared in config files but <strong class="red">never imported</strong> in source code.</div>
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
        with cols[i % 3]:
            st.markdown(
                f"""
            <div class="zombie-tag">
                <span>🧟</span>
                <code>{zombie}</code>
            </div>
            """,
                unsafe_allow_html=True,
            )
