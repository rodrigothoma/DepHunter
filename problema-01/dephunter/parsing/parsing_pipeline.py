"""
Parsing Orchestration Module.

Responsible for receiving categorized files from the ingestion phase,
extracting direct imports from the source code, and mapping declared
dependencies and their versions from project configuration files.
"""

import sys
from dephunter.parsing.import_parser import (
    extract_notebook_imports,
    extract_python_imports,
)
from dephunter.parsing.dep_parser import (
    read_requirements,
    read_pyproject,
    read_uv_lock,
    read_poetry_lock,
    get_project_name,
)


def run_parsing(important_files: dict[str, list[str]]) -> dict:
    """
    Extracts all raw data from the project.
    Filtering and comparison logic is delegated to the Analysis Pipeline.
    """
    import_map = {}
    declared_deps = set()
    installed_versions = {}

    print("📖 1. Extracting imports from source code files...")

    # Process .py scripts
    for path in important_files.get("source_code", []):
        result = extract_python_imports(path)
        if result and "imports" in result:
            for imp in result["imports"]:
                if imp not in import_map:
                    import_map[imp] = set()
                import_map[imp].add(result["arquivo"])

    # Process .ipynb notebooks
    for path in important_files.get("notebooks", []):
        result = extract_notebook_imports(path)
        if result and "imports" in result:
            for imp in result["imports"]:
                if imp not in import_map:
                    import_map[imp] = set()
                import_map[imp].add(result["arquivo"])

    print("📋 2. Extracting declared dependencies and versions...")

    project_name = ""
    # Fetch project name and deps from TOML
    for path in important_files.get("pyproject", []):
        project_name = get_project_name(path)
        declared_deps.update(read_pyproject(path))

    # Fetch deps and versions from requirements.txt
    for path in important_files.get("requirements", []):
        deps, versions = read_requirements(path)
        declared_deps.update(deps)
        installed_versions.update(versions)

    # Fetch exact versions from lockfile (priority over requirements)
    for path in important_files.get("lockfile", []):
        if path.endswith("uv.lock"):
            lock_versions = read_uv_lock(path)
            installed_versions.update(lock_versions)
        elif path.endswith("poetry.lock"):
            lock_versions = read_poetry_lock(path)
            installed_versions.update(lock_versions)

    print("✅ Raw parsing finished!\n")

    return {
        "project_name": project_name,
        "raw_imports": list(import_map.keys()),
        "import_map": import_map,
        "declared_deps": list(declared_deps),
        "installed_versions": installed_versions,
    }
