"""
Native and Project Imports Filtering Module.

Responsible for cleaning the raw imports list, removing what belongs
to the Python standard library and what is the analyzed project's own name.
"""

import sys
from dephunter.analysis.normalization import normalize_package


def analyze_native(raw_imports: list[str], project_name: str) -> list[str]:
    """
    Removes native libraries and the project itself from the imports list.
    """
    native_libs = sys.stdlib_module_names
    clean_imports = []
    normalized_project = normalize_package(project_name)

    for imp in raw_imports:
        norm_imp = normalize_package(imp)

        if norm_imp in native_libs:
            continue
        if norm_imp == normalized_project:
            continue

        clean_imports.append(imp)

    return sorted(list(set(clean_imports)))


def filter_import_map(import_map: dict, project_name: str) -> dict:
    """
    Cleans the mapped imports dictionary, removing keys that
    belong to native libraries or the project itself.
    """
    native_libs = sys.stdlib_module_names
    normalized_project = normalize_package(project_name)

    clean_map = {}
    for imp, files in import_map.items():
        norm_imp = normalize_package(imp)

        # Ignores if native or the project itself
        if norm_imp in native_libs or norm_imp == normalized_project:
            continue

        clean_map[imp] = files

    return clean_map
