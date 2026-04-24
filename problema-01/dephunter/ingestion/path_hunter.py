"""
Directory Traversal Module (Path Hunter).

Responsible for recursively walking through the extracted project directory
and collecting the absolute paths of all files found. This module is crucial for the next step,
where we will filter out unwanted paths and file types. It ensures that we have a comprehensive list of all files to work with
before applying any filters.
"""

import os
import zipfile


def hunt_paths(directory: str) -> list[str]:
    """
    Recursively traverses a directory and returns a list of all file paths.

    Args:
        directory (str): The absolute path of the directory to be scanned.

    Returns:
        list[str]: A list containing the absolute paths of all files found.

    Raises:
        FileNotFoundError: If the provided directory does not exist.
    """
    if not os.path.exists(directory):
        raise FileNotFoundError(f"Error: Directory not found at {directory}")

    found_files: list[str] = []

    for current_directory, _, files in os.walk(directory):
        for file in files:
            complete_file_path = os.path.join(current_directory, file)
            found_files.append(complete_file_path)

    return found_files


def peek_project_folders(zip_file_path: str) -> list[str]:
    """
    Inspects a ZIP archive and returns a list of its root directories.
    Intelligently bypasses the top-level "wrapper" directory if the ZIP
    was downloaded from GitHub or similar platforms.
    """
    folders = set()
    try:
        if not zipfile.is_zipfile(zip_file_path):
            return []

        with zipfile.ZipFile(zip_file_path, "r") as z:
            paths = z.namelist()

        if not paths:
            return []

        first_parts = paths[0].split("/")
        wrapper = first_parts[0] + "/" if len(first_parts) > 1 else None

        if wrapper and all(p.startswith(wrapper) for p in paths):
            for path in paths:
                rel_path = path[len(wrapper) :]
                parts = rel_path.split("/")
                if len(parts) > 1 or rel_path.endswith("/"):
                    if parts[0]:
                        folders.add(parts[0])
        else:
            for path in paths:
                parts = path.split("/")
                if len(parts) > 1 or path.endswith("/"):
                    if parts[0]:
                        folders.add(parts[0])

    except Exception as e:
        print(f"Error peeking into the ZIP file: {e}")

    return sorted(list(folders))
