"""
File Filtering and Categorization Module.

Responsible for receiving all extracted project paths, cleaning unwanted
directories and extensions (like trash and test folders), and separating
useful files into their respective categories for Parsing.
"""

from pathlib import Path
from dephunter.constants import ALLOWED_EXTENSIONS

# Dispatch Table: Maps file names or suffixes directly to their target categories
CATEGORY_MAP = {
    "requirements.txt": "requirements",
    "pyproject.toml": "pyproject",
    "uv.lock": "lockfile",
    ".py": "source_code",
    ".ipynb": "notebooks",
    "poetry.lock": "lockfile",
}


def file_filter(
    all_paths: list[str], paths_to_ignore: list[str]
) -> dict[str, list[str]]:
    """
    Filters files that will proceed to the parsing stage.

    Takes the list of paths sent by path_hunter and categorizes them into a
    dictionary. It ignores unwanted directories (like tests and docs)
    and ensures only files with allowed extensions or names pass through.

    Args:
        all_paths (list[str]): Full list of file paths to be analyzed.
        paths_to_ignore (list[str]): List of folder names to be ignored.

    Returns:
        dict[str, list[str]]: Dictionary containing file paths divided
                              by category (source_code, requirements, pyproject, lockfile).
    """
    important_files = {
        "source_code": [],
        "requirements": [],
        "notebooks": [],
        "pyproject": [],
        "lockfile": [],
    }

    for path in all_paths:
        p = Path(path)

        # Optimization: Checks if the ignored term is present in the current path
        if not set(p.parts).isdisjoint(paths_to_ignore):
            continue

        # Checks if the file has an allowed extension
        if p.suffix not in ALLOWED_EXTENSIONS:
            continue

        # Tries to route by exact file name first, then by suffix
        category = CATEGORY_MAP.get(p.name) or CATEGORY_MAP.get(p.suffix)

        if category and category in important_files:
            important_files[category].append(path)

    return important_files

