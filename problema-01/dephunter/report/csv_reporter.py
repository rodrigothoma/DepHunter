"""
Módulo de Geração de Relatórios CSV.
"""

import csv
import io
import os


def build_csv_report(analysis_results: dict) -> str:
    """
    Monta e retorna o relatório CSV como string.

    Args:
        analysis_results: dicionário com os resultados da análise.

    Returns:
        str: string CSV formatada.
    """
    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(["Category", "Package", "Details"])

    for pkg in analysis_results["zombies"]:
        writer.writerow(["Zombie", pkg, "Not used in code"])

    for pkg, files in analysis_results["ghosts"].items():
        files_str = "|".join(files)
        writer.writerow(["Ghost", pkg, f"Found in: {files_str}"])

    for item in analysis_results["outdated"]:
        if item.get("status") == "not_found":
            writer.writerow(["Outdated", item["package"], "Not found on PyPI"])
        else:
            msg = f"{item['current_version']} -> {item['latest_version']}"
            writer.writerow(["Outdated", item["package"], msg])

    return output.getvalue()


def generate_csv_report(analysis_results: dict, output_path: str) -> None:
    """
    Gera um CSV onde cada linha é uma ocorrência encontrada pelos analisadores.
    
    Args:
        analysis_results: dicionário com os resultados da análise.
        output_path: caminho onde o arquivo CSV será salvo.

    """
    csv_str = build_csv_report(analysis_results)

    os.makedirs(os.path.dirname(os.path.abspath(output_path)), exist_ok=True)

    with open(output_path, mode="w", newline="", encoding="utf-8") as f:
        f.write(csv_str)

    print(f"✅ Relatório CSV gerado em: {output_path}")
