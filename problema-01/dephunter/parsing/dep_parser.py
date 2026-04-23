"""
Dependency Configuration Files Reading Module.

Responsible for scanning package management files
(requirements.txt, pyproject.toml, uv.lock, poetry.lock) to extract the project name,
the list of dependencies declared by the developer, and the exact pinned versions.
"""

import re
import tomllib
from pathlib import Path


def read_requirements(file_path: str) -> tuple[list[str], dict[str, str]]:
    """
    Reads a requirements.txt file.
    Returns a tuple with:
    1. List of declared dependencies (e.g., ['requests', 'pandas'])
    2. Dictionary with required versions (e.g., {'pandas': '2.0.0', 'requests': '2.31.0'})
    """
    declared = []
    exact_versions = {}
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            for line in file:
                line = line.strip()
                if not line or line.startswith("#"):
                    continue

                # Splits the line at the first mathematical sign it finds
                parts = re.split(r"[=<>~!]+", line, maxsplit=1)
                name = parts[0].strip()

                if name:
                    declared.append(name)

                    # If the 'parts' list has length > 1, it means a version was declared
                    if len(parts) > 1:
                        version = parts[1].split(";")[0].strip()
                        exact_versions[name] = version

    except Exception as e:
        print(f"Error reading {file_path}: {e}")

    return declared, exact_versions


def read_pyproject(file_path: str) -> list[str]:
    """
    Reads a pyproject.toml file.
    Extracts only the names of the dependencies declared in the [project.dependencies] block.
    """
    declared = []
    try:
        with open(file_path, "rb") as file:
            data = tomllib.load(file)

        deps = data.get("project", {}).get("dependencies", [])

        for dep in deps:
            name = re.split(r"[=<>~!]", dep)[0].strip()
            if name:
                declared.append(name)

    except Exception as e:
        print(f"Error reading {file_path}: {e}")

    return declared


def read_uv_lock(file_path: str) -> dict[str, str]:
    """
    Reads a uv.lock file.
    Extracts the package name and the EXACT installed version.
    """
    exact_versions = {}
    try:
        with open(file_path, "rb") as file:
            data = tomllib.load(file)

        packages = data.get("package", [])

        for package in packages:
            name = package.get("name")
            version = package.get("version")
            if name and version:
                exact_versions[name] = version

    except Exception as e:
        print(f"Error reading {file_path}: {e}")

    return exact_versions


def read_poetry_lock(file_path: str) -> dict[str, str]:
    """
    Reads a poetry.lock file.
    Extracts the package name and the EXACT installed version.
    """
    exact_versions = {}
    try:
        with open(file_path, "rb") as file:
            data = tomllib.load(file)

        packages = data.get("package", [])

        for package in packages:
            name = package.get("name")
            version = package.get("version")
            if name and version:
                exact_versions[name] = version

    except Exception as e:
        print(f"Error reading {file_path}: {e}")

    return exact_versions


def get_project_name(file_path: str) -> str:
    """
    Reads pyproject.toml and discovers the name of the project being analyzed.
    """
    try:
        with open(file_path, "rb") as file:
            data = tomllib.load(file)

        return data.get("project", {}).get("name", "")

    except Exception as e:
        print(f"Error trying to read the project name in {file_path}: {e}")
        return ""


# Dispatch Table: Maps the lockfile name to its reading function.
# Must be defined after the functions so Python can resolve the references.
LOCKFILE_PARSERS = {
    "uv.lock": read_uv_lock,
    "poetry.lock": read_poetry_lock,
}


def process_all_dependencies(
    important_files: dict[str, list[str]],
) -> tuple[set[str], dict[str, str], str]:
    """
    Facade to process all dependency files at once.
    Consumes the dictionary of categorized files and resolves internal calls
    using the Dispatch Table to avoid if/elif structures.
    """
    declared_deps = set()
    installed_versions = {}
    project_name = ""

    # Fetch name and deps from pyproject.toml
    for path in important_files.get("pyproject", []):
        project_name = get_project_name(path)
        declared_deps.update(read_pyproject(path))

    # Fetch deps and versions from requirements.txt
    for path in important_files.get("requirements", []):
        deps, versions = read_requirements(path)
        declared_deps.update(deps)
        installed_versions.update(versions)

    # Fetch exact versions from lockfiles using the dispatch table
    for path in important_files.get("lockfile", []):
        file_name = Path(path).name
        parser_func = LOCKFILE_PARSERS.get(file_name)

        if parser_func:
            installed_versions.update(parser_func(path))

    return declared_deps, installed_versions, project_name
