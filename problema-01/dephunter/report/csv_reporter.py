"""csv_reporter.py
Módulo de Geração de Relatórios CSV.
"""

import csv
import io
from dephunter.report.file_utils import save_to_file


def build_csv_report(analysis_results: dict) -> str:
    """
    Monta e retorna o relatório CSV como string.

    Args:
        analysis_results: dicionário com os resultados da análise.

    Returns:
        str: string CSV formatada.
    """
    output = io.StringIO()
    writer = csv.writer(output, delimiter=";")
    writer.writerow(
        [
            "Category",
            "Package",
            "Current_Version",
            "Latest_Version",
            "Upload_Date",
            "Details",
        ]
    )

    for pkg in analysis_results["zombies"]:
        writer.writerow(["Zombie", pkg, "", "", "", "Not used in code"])

    for pkg, files in analysis_results["ghosts"].items():
        writer.writerow(["Ghost", pkg, "", "", "", f"Found in: {'|'.join(files)}"])

    for item in analysis_results["outdated"]:
        if item.get("status") == "not_found":
            writer.writerow(
                ["Outdated", item["package"], "", "", "", "Not found on PyPI"]
            )
        else:
            writer.writerow(
                [
                    "Outdated",
                    item["package"],
                    item.get("current_version", ""),
                    item.get("latest_version", ""),
                    item.get("upload_date", ""),
                    "",
                ]
            )

    return output.getvalue()


def generate_csv_report(analysis_results: dict, output_path: str) -> None:
    """
    Salva o relatório CSV em um arquivo.

    Args:
        analysis_results: dicionário com os resultados da análise.
        output_path: caminho onde o arquivo será salvo.
    """
    save_to_file(build_csv_report(analysis_results), output_path)
    print(f"✅ Relatório CSV gerado em: {output_path}")
