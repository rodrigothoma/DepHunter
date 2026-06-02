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
    Builds and returns the CSV report as a formatted string with expanded columns.

    Includes a BOM-compatible separator hint for Excel, then writes one row per
    finding across zombies, ghosts, and outdated packages.

    Args:
        analysis_results: Dictionary containing 'zombies', 'ghosts', and 'outdated' lists.

    Returns:
        A semicolon-delimited CSV string ready for download or file output.
    """
    output = io.StringIO()

    # Hints Excel to use semicolon as the column delimiter on open.
    output.write("sep=;\n")

    writer = csv.writer(output, delimiter=";")

    writer.writerow(
        [
            "Category",
            "Package",
            "Current Version",
            "Latest Version",
            "Release Date",
            "Size (Bytes)",
            "Notes/Files",
        ]
    )

    # 1. Zombies
    for pkg in analysis_results.get("zombies", []):
        writer.writerow(
            [
                "Zombie",
                pkg.get("package"),
                "N/A",
                "N/A",
                pkg.get("upload_date", "N/A"),
                pkg.get("size_bytes", 0),
                "Declared but not used in code",
            ]
        )

    # 2. Ghosts
    for pkg in analysis_results.get("ghosts", []):
        files_str = "|".join(pkg.get("files", []))
        writer.writerow(
            [
                "Ghost",
                pkg.get("package"),
                "N/A",
                "N/A",
                pkg.get("upload_date", "N/A"),
                pkg.get("size_bytes", 0),
                f"Found in: {files_str}",
            ]
        )

    # 3. Outdated
    for item in analysis_results.get("outdated", []):
        status = item.get("status")
        package = item.get("package")
        current = item.get("current_version", "N/A")
        latest = item.get("latest_version", "N/A")
        date = item.get("upload_date", "N/A")
        size = item.get("size_bytes", 0)

        if status == "not_found":
            writer.writerow(
                [
                    "Outdated",
                    package,
                    current,
                    "Not Found",
                    "N/A",
                    0,
                    "Package not found on PyPI",
                ]
            )
        elif status == "connection_error":
            writer.writerow(
                [
                    "Outdated",
                    package,
                    current,
                    "Error",
                    "N/A",
                    0,
                    "PyPI connection error",
                ]
            )
        else:
            writer.writerow(
                [
                    "Outdated",
                    package,
                    current,
                    latest,
                    date,
                    size,
                    "Newer version available",
                ]
            )

    return output.getvalue()


def generate_csv_report(analysis_results: dict[str, Any], output_path: str) -> None:
    """
    Generates a CSV file from the analysis results and writes it to disk.

    Creates any missing parent directories before writing. Safe to call
    with bare filenames (no directory component).

    Args:
        analysis_results: Dictionary containing 'zombies', 'ghosts', and 'outdated' lists.
        output_path: The absolute or relative path where the CSV file will be saved.
    """
    csv_str = build_csv_report(analysis_results)

    dir_name = os.path.dirname(os.path.abspath(output_path))
    if dir_name:
        os.makedirs(dir_name, exist_ok=True)

    with open(output_path, mode="w", newline="", encoding="utf-8") as f:
        f.write(csv_str)

    logger.info(f"CSV report generated at: {output_path}")
