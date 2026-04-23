"""
Directory Traversal Module (Path Hunter).

Responsible for recursively walking through the extracted project directory
and collecting the absolute paths of all files found. This module is crucial for the next step, 
where we will filter out unwanted paths and file types. It ensures that we have a comprehensive list of all files to work with 
before applying any filters.
"""

import os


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
