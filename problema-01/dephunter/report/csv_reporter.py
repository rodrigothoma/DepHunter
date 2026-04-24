"""
CSV Report Generation Module.

Responsible for converting the analysis results dictionary (containing
zombies, ghosts, and outdated packages) into a formatted CSV string
and safely writing it to the filesystem.
"""

import csv
import io
import os
import logging
from typing import Any

logger = logging.getLogger(__name__)

def build_csv_report(analysis_results: dict[str, Any]) -> str:
    """
    Builds and returns the CSV report as a string.

    Args:
        analysis_results (dict[str, Any]): Dictionary containing the analysis results.

    Returns:
        str: Formatted CSV string.
    """
    output = io.StringIO()

    # Native instruction to ensure column separation in Excel
    output.write("sep=;\n")

    writer = csv.writer(output, delimiter=";")
    writer.writerow(["Category", "Package", "Details"])

    for pkg in analysis_results.get("zombies", []):
        writer.writerow(["Zombie", pkg, "Not used in code"])

    for pkg, files in analysis_results.get("ghosts", {}).items():
        files_str = "|".join(files)
        writer.writerow(["Ghost", pkg, f"Found in: {files_str}"])

    for item in analysis_results.get("outdated", []):
        if item.get("status") == "not_found":
            writer.writerow(["Outdated", item["package"], "Not found on PyPI"])
        elif item.get("status") == "connection_error":
            writer.writerow(["Outdated", item["package"], "PyPI connection error"])
        else:
            msg = f"{item.get('current_version', '')} -> {item.get('latest_version', '')}"
            writer.writerow(["Outdated", item["package"], msg])

    return output.getvalue()


def generate_csv_report(analysis_results: dict[str, Any], output_path: str) -> None:
    """
    Generates a CSV file where each row is an occurrence found by the analyzers.

    Args:
        analysis_results (dict[str, Any]): Dictionary containing the analysis results.
        output_path (str): The absolute or relative path where the CSV file will be saved.

    Returns:
        None
    """
    csv_str = build_csv_report(analysis_results)

    os.makedirs(os.path.dirname(os.path.abspath(output_path)), exist_ok=True)

    with open(output_path, mode="w", newline="", encoding="utf-8") as f:
        f.write(csv_str)

    logger.info(f"CSV report generated at: {output_path}")
