"""json_reporter.py
Módulo de Geração de Relatórios JSON.
"""

import json
import os
from datetime import datetime
from dephunter.report.file_utils import save_to_file


def build_json_report(analysis_results: dict) -> str:
    """
    Monta e retorna o relatório JSON como string.

    Args:
        analysis_results: dicionário com os resultados da análise.

    Returns:
        str: string JSON formatada.
    """
    report = {
        "timestamp": datetime.now().isoformat(),
        "summary": {
            "zombies_count": len(analysis_results["zombies"]),
            "ghosts_count": len(analysis_results["ghosts"]),
            "outdated_count": len(analysis_results["outdated"]),
        },
        "details": analysis_results,
    }
    return json.dumps(report, indent=4, ensure_ascii=False)


def generate_json_report(analysis_results: dict, output_path: str) -> None:
    """
    Salva o relatório JSON em um arquivo.

    Args:
        analysis_results: dicionário com os resultados da análise.
        output_path: caminho onde o arquivo será salvo.
    """
    save_to_file(build_json_report(analysis_results), output_path)
    print(f"✅ Relatório JSON gerado em: {output_path}")
