"""
JSON Report Generation Module.

Responsible for structuring the analysis results into a JSON format,
calculating summary statistics (counts for each category), and safely
writing the final structured data to the filesystem.
"""

import json
import os
import logging
from datetime import datetime
from typing import Any

logger = logging.getLogger(__name__)


def build_json_report(analysis_results: dict[str, Any]) -> str:
    """
    Builds and returns the JSON report as a formatted string.

    Includes a timestamp, a summary with counts per category, and the
    full enriched analysis details for all zombies, ghosts, and outdated packages.

    Args:
        analysis_results: Dictionary containing 'zombies', 'ghosts', and 'outdated' lists.

    Returns:
        A pretty-printed JSON string with ensure_ascii=False for Unicode safety.
    """
    report = {
        "timestamp": datetime.now().isoformat(),
        "summary": {
            "zombies_count": len(analysis_results.get("zombies", [])),
            "ghosts_count": len(analysis_results.get("ghosts", [])),
            "outdated_count": len(analysis_results.get("outdated", [])),
        },
        "details": analysis_results,
    }
    return json.dumps(report, indent=4, ensure_ascii=False)


def generate_json_report(analysis_results: dict[str, Any], output_path: str) -> None:
    """
    Transforms the analysis dictionary into a structured JSON file and saves it to disk.

    Creates any missing parent directories before writing. Safe to call
    with bare filenames (no directory component).

    Args:
        analysis_results: Dictionary containing 'zombies', 'ghosts', and 'outdated' lists.
        output_path: The absolute or relative path where the JSON file will be saved.
    """
    json_str = build_json_report(analysis_results)

    dir_name = os.path.dirname(os.path.abspath(output_path))
    if dir_name:
        os.makedirs(dir_name, exist_ok=True)

    with open(output_path, "w", encoding="utf-8") as f:
        f.write(json_str)

    logger.info(f"JSON report generated at: {output_path}")
