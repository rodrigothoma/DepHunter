"""
Dependency Configuration Files Reading Module.

Responsible for scanning package management files
(requirements.txt, pyproject.toml, uv.lock, poetry.lock) to extract the project name,
the list of dependencies declared by the developer, and the exact pinned versions.
"""

import re
import tomllib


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
