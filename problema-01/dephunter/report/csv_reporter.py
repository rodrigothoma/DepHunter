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
    Builds and returns the CSV report as a string with expanded columns.

    Args:
        analysis_results (dict[str, Any]): Dictionary containing the analysis results.

    Returns:
        str: Formatted CSV string.
    """
    output = io.StringIO()

    # Native instruction to ensure column separation in Excel
    output.write("sep=;\n")

    writer = csv.writer(output, delimiter=";")
    
    writer.writerow([
        "Category", 
        "Package", 
        "Current Version", 
        "Latest Version", 
        "Release Date", 
        "Size (Bytes)", 
        "Notes/Files"
    ])

    # 1. Zombies
    for pkg in analysis_results.get("zombies", []):
        writer.writerow([
            "Zombie",
            pkg.get("package"),
            "N/A",
            "N/A",
            pkg.get("upload_date", "N/A"),
            pkg.get("size_bytes", 0),
            "Declared but not used in code"
        ])

    # 2. Ghosts
    for pkg in analysis_results.get("ghosts", []):
        files_str = "|".join(pkg.get("files", []))
        writer.writerow([
            "Ghost",
            pkg.get("package"),
            "N/A",
            "N/A",
            pkg.get("upload_date", "N/A"),
            pkg.get("size_bytes", 0),
            f"Found in: {files_str}"
        ])

    # 3. Outdated
    for item in analysis_results.get("outdated", []):
        status = item.get("status")
        package = item.get("package")
        current = item.get("current_version", "N/A")
        latest = item.get("latest_version", "N/A")
        date = item.get("upload_date", "N/A")
        size = item.get("size_bytes", 0)

        if status == "not_found":
            writer.writerow(["Outdated", package, current, "Not Found", "N/A", 0, "Package not found on PyPI"])
        elif status == "connection_error":
            writer.writerow(["Outdated", package, current, "Error", "N/A", 0, "PyPI connection error"])
        else:
            writer.writerow(["Outdated", package, current, latest, date, size, "Newer version available"])

    return output.getvalue()


def generate_csv_report(analysis_results: dict[str, Any], output_path: str) -> None:
    """
    Generates a CSV file where each row is an occurrence found by the analyzers.

    Args:
        analysis_results (dict[str, Any]): Dictionary containing the analysis results.
        output_path (str): The absolute or relative path where the CSV file will be saved.
    """
    csv_str = build_csv_report(analysis_results)

    os.makedirs(os.path.dirname(os.path.abspath(output_path)), exist_ok=True)

    with open(output_path, mode="w", newline="", encoding="utf-8") as f:
        f.write(csv_str)

    logger.info(f"CSV report generated at: {output_path}")