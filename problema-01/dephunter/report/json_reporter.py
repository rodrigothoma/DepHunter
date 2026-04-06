"""
Módulo de Geração de Relatórios JSON.
"""

import json
import os
from datetime import datetime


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
    Transforma o dicionário de análise em um arquivo JSON estruturado.

    Args:
        analysis_results: dicionário com os resultados da análise.
        output_path: caminho onde o arquivo JSON será salvo.

    """
    json_str = build_json_report(analysis_results)

    os.makedirs(os.path.dirname(os.path.abspath(output_path)), exist_ok=True)

    with open(output_path, "w", encoding="utf-8") as f:
        f.write(json_str)

    print(f"✅ Relatório JSON gerado em: {output_path}")
