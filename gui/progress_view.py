"""
Progress View Module.

Responsible for rendering the animated multi-phase progress indicator
displayed during the dependency analysis pipeline execution.
"""

import streamlit as st


def _phase_html(
    label: str, desc_waiting: str, desc_done: str, state: str, index: int
) -> str:
    """
    Generates the HTML block for a single analysis phase indicator.

    Args:
        label: Short display name for the phase (e.g., 'Ingestion').
        desc_waiting: Description shown while the phase is pending or running.
        desc_done: Description shown after the phase completes successfully.
        state: One of 'waiting', 'active', or 'done'.
        index: The 1-based phase number shown in the label.

    Returns:
        An HTML string representing the styled phase card.
    """
    phase_class = {"waiting": "", "active": "active", "done": "done"}[state]
    icons = {
        "waiting": f'<i class="fa-solid fa-circle-{index}" style="font-size:0.75rem"></i>',
        "active": '<i class="fa-solid fa-spinner fa-spin" style="font-size:0.75rem"></i>',
        "done": '<i class="fa-solid fa-check" style="font-size:0.75rem"></i>',
    }
    badges = {"waiting": "Pending", "active": "Running", "done": "Done"}
    desc = desc_done if state == "done" else desc_waiting

    return (
        f'<div class="dh-phase {phase_class}">'
        f'<div class="dh-phase-icon">{icons[state]}</div>'
        f'<div class="dh-phase-text">'
        f'<div class="dh-phase-label">Phase {index} &mdash; {label}</div>'
        f'<div class="dh-phase-desc">{desc}</div>'
        f"</div>"
        f'<div class="dh-phase-badge">{badges[state]}</div>'
        f"</div>"
    )


def render_progress(
    placeholder,
    phase1: str,
    phase2: str,
    phase3: str,
    title: str,
) -> None:
    """
    Renders the three-phase progress indicator into a Streamlit placeholder.

    Each phase state must be one of 'waiting', 'active', or 'done'.
    Call this function repeatedly with updated states to animate the progress.

    Args:
        placeholder: A Streamlit placeholder object (from st.empty()) to render into.
        phase1: State of the Ingestion phase ('waiting', 'active', or 'done').
        phase2: State of the Parsing phase ('waiting', 'active', or 'done').
        phase3: State of the Analysis phase ('waiting', 'active', or 'done').
        title: The headline text displayed above the phase cards.
    """
    p1 = _phase_html(
        "Ingestion",
        "Unzipping and reading files...",
        "Files extracted successfully.",
        phase1,
        1,
    )
    p2 = _phase_html(
        "Parsing",
        "Building AST and mapping imports...",
        "Code mapped, dependencies parsed.",
        phase2,
        2,
    )
    p3 = _phase_html(
        "Analysis",
        "Cross-referencing and hunting bugs...",
        "All anomalies detected and reported.",
        phase3,
        3,
    )

    html = (
        '<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.0/css/all.min.css">'
        '<div class="dh-progress-container">'
        f'<div class="dh-progress-title">&#x2B21; &nbsp;{title}</div>'
        f"{p1}{p2}{p3}"
        "</div>"
    )
    placeholder.markdown(html, unsafe_allow_html=True)
