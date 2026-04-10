"""export_view.py
Módulo responsável pela exportação dos relatórios em JSON e CSV na interface gráfica.
"""

import streamlit as st
from dephunter.report.json_reporter import build_json_report
from dephunter.report.csv_reporter import build_csv_report


def render(results: dict) -> None:
    """
    Renderiza a aba de exportação com botões de download para JSON e CSV.

    Args:
        results: dicionário com os resultados da análise.
    """
    st.subheader("💾 Exportar Relatório")

    json_str = build_json_report(results)
    csv_str = build_csv_report(results)

    col1, col2 = st.columns(2)

    with col1:
        st.download_button(
            label="⬇️ Baixar JSON",
            data=json_str,
            file_name="dephunter_report.json",
            mime="application/json",
        )

    with col2:
        st.download_button(
            label="⬇️ Baixar CSV",
            data=csv_str,
            file_name="dephunter_report.csv",
            mime="text/csv",
        )
