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
