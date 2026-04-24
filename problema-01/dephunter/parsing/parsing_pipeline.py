"""
Parsing Orchestration Module.

Responsible for receiving categorized files from the ingestion phase,
extracting direct imports from the source code, and mapping declared
dependencies and their versions from project configuration files.
"""

from dephunter.parsing.import_parser import process_all_imports
from dephunter.parsing.dep_parser import process_all_dependencies
from dephunter.parsing.project_mapper import map_local_modules


def run_parsing(important_files: dict[str, list[str]]) -> dict:
    """
    Extracts all raw data from the project.
    Filtering and comparison logic is delegated to the Analysis Pipeline.
    """

    print("📖 1. Extracting imports from source code files...")
    import_map = process_all_imports(important_files)

    print("📋 2. Extracting declared dependencies and versions...")
    declared_deps, installed_versions, project_name = process_all_dependencies(
        important_files
    )

    print("🔍 3. Mapping dynamic local modules...")
    dynamic_local_modules, shadowed_modules = map_local_modules(
        source_files=important_files.get("source_code", []),
        project_name=project_name,
        declared_deps=list(declared_deps),
    )

    print("✅ Raw parsing finished!\n")

    return {
        "project_name": project_name,
        "raw_imports": list(import_map.keys()),
        "import_map": import_map,
        "declared_deps": list(declared_deps),
        "installed_versions": installed_versions,
        "dynamic_local_modules": dynamic_local_modules,
        "shadowed_modules": shadowed_modules,
    }
