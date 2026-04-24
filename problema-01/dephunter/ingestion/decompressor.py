"""
Module responsible for the initial data ingestion stage.

It contains the function that decompresses the project to be analyzed. It creates a
temporary directory to store the extracted files and returns the path to this
directory to be used later by the `path_hunter` module, which will search for
relevant files.
"""

import zipfile
import tempfile
import os


def extract_project(zip_file_path: str) -> str:
    """
    Takes the path to a .zip file, creates a temporary directory,
    extracts its contents, and returns the absolute path to this new directory.

    Args:
        zip_file_path (str): The path to the .zip file to be analyzed.

    Returns:
        str: The absolute path of the temporary directory containing the extracted files.

    Raises:
        FileNotFoundError: If the specified zip file does not exist.
        ValueError: If the provided file is not a valid .zip archive.
    """

    if not os.path.exists(zip_file_path):
        raise FileNotFoundError(f"Error: The file was not found at {zip_file_path}")

    if not zipfile.is_zipfile(zip_file_path):
        raise ValueError(
            f"Error: The provided file is not a valid .zip archive: {zip_file_path}"
        )

    temp_directory = tempfile.mkdtemp(prefix="analysis_project_")

    with zipfile.ZipFile(zip_file_path, "r") as zip_ref:
        zip_ref.extractall(temp_directory)

    return temp_directory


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
