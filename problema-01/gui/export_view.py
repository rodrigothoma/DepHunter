"""
Export View Module.

Responsible for rendering the export options tab in the GUI,
allowing users to download the analysis results as JSON or CSV files.
"""

import streamlit as st
from dephunter.report.json_reporter import build_json_report
from dephunter.report.csv_reporter import build_csv_report


def render(results: dict) -> None:
    """
    Renders the export tab with download buttons for JSON and CSV reports.

    Args:
        results: Dictionary containing the full analysis results
                 ('zombies', 'ghosts', 'outdated') to be serialized and exported.
    """
    json_str = build_json_report(results)
    csv_str = build_csv_report(results)

    col1, col2 = st.columns(2)

    with col1:
        st.markdown(
            """
        <div class="export-card">
            <div class="export-card-icon">{ }</div>
            <div class="export-card-title">JSON Report</div>
            <div class="export-card-desc">Structured data, ideal for integrations</div>
        </div>
        """,
            unsafe_allow_html=True,
        )
        st.download_button(
            label="Download JSON",
            data=json_str,
            file_name="dephunter_report.json",
            mime="application/json",
            width="stretch",
        )

    with col2:
        st.markdown(
            """
        <div class="export-card">
            <div class="export-card-icon"><i class="fa-solid fa-file-csv"></i></div>
            <div class="export-card-title">CSV Report</div>
            <div class="export-card-desc">Tabular format, ideal for spreadsheets</div>
        </div>
        """,
            unsafe_allow_html=True,
        )
        st.download_button(
            label="Download CSV",
            data=csv_str,
            file_name="dephunter_report.csv",
            mime="text/csv",
            width="stretch",
        )
