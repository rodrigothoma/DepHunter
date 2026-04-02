"""
Módulo de Geração de Relatórios JSON.
"""

import json
import os
from datetime import datetime


def generate_json_report(analysis_results: dict, output_path: str) -> None:
    """
    Transforma o dicionário de análise em um arquivo JSON estruturado.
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

    os.makedirs(os.path.dirname(os.path.abspath(output_path)), exist_ok=True)

    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(report, f, indent=4, ensure_ascii=False)

    print(f"✅ Relatório JSON gerado em: {output_path}")
