"""
Shared File Utilities Module.

Provides helper functions for safe file I/O operations used across
the report generation modules.
"""

import os


def save_to_file(content: str, output_path: str) -> None:
    """
    Writes a string to a file, creating any missing parent directories.

    Handles the edge case where output_path has no directory component
    (e.g., a bare filename like 'report.csv') by skipping makedirs,
    since the current working directory always exists.

    Args:
        content: The string content to write to the file.
        output_path: The destination file path (absolute or relative).
    """
    dir_name = os.path.dirname(os.path.abspath(output_path))
    if dir_name:
        os.makedirs(dir_name, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(content)
