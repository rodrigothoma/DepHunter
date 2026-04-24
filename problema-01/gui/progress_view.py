"""
Progress View Module.
Responsible for rendering the animated progress steps during the analysis.
"""

import streamlit as st


def _phase_html(
    label: str, desc_waiting: str, desc_done: str, state: str, index: int
) -> str:
    """Gera o HTML de uma fase da análise."""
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
    placeholder, phase1: str, phase2: str, phase3: str, title: str
) -> None:
    """Renderiza as 3 fases de progresso no placeholder fornecido."""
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
