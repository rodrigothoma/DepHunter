"""
Dependency Configuration Files Reading Module.

Responsible for scanning package management files
(requirements.txt, pyproject.toml, uv.lock, poetry.lock) to extract the project name,
the list of dependencies declared by the developer, and the exact pinned versions.
"""

import re
import tomllib
from pathlib import Path


def _extract_dep_names(deps: list[str]) -> list[str]:
    """
    Strips version specifiers, extras, and environment markers from a list of PEP 508 strings.
    Handles formats like 'requests>=2.0', 'celery[redis]>=5', 'python-dotenv; os_name=="posix"'.
    """
    names = []
    for dep in deps:
        name = re.split(r"[=<>~!\[;@\s(]", dep)[0].strip()
        if name and name.lower() != "python":
            names.append(name)
    return names


def read_requirements(file_path: str) -> tuple[list[str], dict[str, str]]:
    """Reads a requirements.txt file."""
    declared = []
    exact_versions = {}
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            for line in file:
                line = line.strip()
                if not line or line.startswith("#"):
                    continue

                parts = re.split(r"[=<>~!]+", line, maxsplit=1)
                name = parts[0].strip()
                name = name.split(";")[0].strip()

                if name and name.lower() != "python":
                    declared.append(name)
                    if len(parts) > 1:
                        version = parts[1].split(";")[0].strip()
                        exact_versions[name] = version

    except Exception as e:
        print(f"Error reading {file_path}: {e}")

    return declared, exact_versions


def read_pyproject(file_path: str, include_dev_groups: bool = False) -> list[str]:
    """
    Reads a pyproject.toml file and extracts all declared dependency names
    from standard PEP 621, UV, and Poetry blocks.

    Args:
        file_path: Path to the pyproject.toml file.
        include_dev_groups: If True, also reads [dependency-groups] (dev/CI/docs/typing groups).
                            Defaults to False to avoid false zombie positives from tool deps
                            like pytest, ruff, sphinx, mypy that are never imported in runtime code.
    """
    declared = []
    try:
        with open(file_path, "rb") as file:
            data = tomllib.load(file)

        # 1. PEP 621: [project.dependencies] and [project.optional-dependencies]
        pep621_deps = data.get("project", {}).get("dependencies", [])
        declared.extend(_extract_dep_names(pep621_deps))

        optional_deps = data.get("project", {}).get("optional-dependencies", {})
        for group_deps in optional_deps.values():
            declared.extend(_extract_dep_names(group_deps))

        # 2. Poetry: [tool.poetry.dependencies] and [tool.poetry.group]
        poetry_deps = data.get("tool", {}).get("poetry", {}).get("dependencies", {})
        for name, constraint in poetry_deps.items():
            if name.lower() == "python":
                continue
            clean = re.split(r"[=<>~!\[;@\s(]", name)[0].strip()
            if clean:
                declared.append(clean)

        poetry_groups = data.get("tool", {}).get("poetry", {}).get("group", {})
        for group in poetry_groups.values():
            group_deps = group.get("dependencies", {})
            for name in group_deps:
                if name.lower() == "python":
                    continue
                clean = re.split(r"[=<>~!\[;@\s(]", name)[0].strip()
                if clean:
                    declared.append(clean)

        # 3. PEP 735 / UV: [dependency-groups]
        # Only read if explicitly requested — these are dev/CI groups (tests, docs, typing, etc.)
        # and their packages (pytest, ruff, sphinx...) are never imported in runtime code,
        # which would inflate the zombie count with false positives.
        if include_dev_groups:
            dependency_groups = data.get("dependency-groups", {})
            for group_deps in dependency_groups.values():
                string_deps = [d for d in group_deps if isinstance(d, str)]
                declared.extend(_extract_dep_names(string_deps))

    except Exception as e:
        print(f"Error reading {file_path}: {e}")

    # Remove duplicates preserving order
    seen = set()
    result = []
    for name in declared:
        if name not in seen:
            seen.add(name)
            result.append(name)

    return result


def read_uv_lock(file_path: str) -> dict[str, str]:
    """Reads a uv.lock file."""
    exact_versions = {}
    try:
        with open(file_path, "rb") as file:
            data = tomllib.load(file)

        for package in data.get("package", []):
            name = package.get("name")
            version = package.get("version")
            if name and version:
                exact_versions[name] = version
    except Exception as e:
        print(f"Error reading {file_path}: {e}")
    return exact_versions


def read_poetry_lock(file_path: str) -> dict[str, str]:
    """Reads a poetry.lock file."""
    exact_versions = {}
    try:
        with open(file_path, "rb") as file:
            data = tomllib.load(file)

        for package in data.get("package", []):
            name = package.get("name")
            version = package.get("version")
            if name and version:
                exact_versions[name] = version
    except Exception as e:
        print(f"Error reading {file_path}: {e}")
    return exact_versions


def get_project_name(file_path: str) -> str:
    """Reads pyproject.toml and returns the project name."""
    try:
        with open(file_path, "rb") as file:
            data = tomllib.load(file)

        name = data.get("project", {}).get("name", "")
        if name:
            return name

        return data.get("tool", {}).get("poetry", {}).get("name", "")
    except Exception as e:
        print(f"Error trying to read the project name in {file_path}: {e}")
        return ""


LOCKFILE_PARSERS = {
    "uv.lock": read_uv_lock,
    "poetry.lock": read_poetry_lock,
}


def process_all_dependencies(
    important_files: dict[str, list[str]],
    include_dev_groups: bool = False,
) -> tuple[set[str], dict[str, str], str]:
    """
    Facade that processes all dependency files in a single pass.

    Args:
        important_files: Dictionary of categorized file paths.
        include_dev_groups: Passed through to read_pyproject. When True, includes
                            [dependency-groups] (dev/CI/docs/typing). Defaults to False.
    """
    declared_deps: set[str] = set()
    installed_versions: dict[str, str] = {}
    project_name = ""

    for path in important_files.get("pyproject", []):
        project_name = get_project_name(path)
        declared_deps.update(
            read_pyproject(path, include_dev_groups=include_dev_groups)
        )

    for path in important_files.get("requirements", []):
        deps, versions = read_requirements(path)
        declared_deps.update(deps)
        installed_versions.update(versions)

    for path in important_files.get("lockfile", []):
        file_name = Path(path).name
        parser_func = LOCKFILE_PARSERS.get(file_name)
        if parser_func:
            installed_versions.update(parser_func(path))

    return declared_deps, installed_versions, project_name
