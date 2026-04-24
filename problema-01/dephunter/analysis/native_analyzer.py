"""
Native and Project Imports Filtering Module.

Responsible for cleaning the raw imports list, removing what belongs
to the Python standard library, the analyzed project's own name,
and dynamically mapped local modules.
"""

import sys
from dephunter.analysis.normalization import normalize_package


def analyze_native(
    raw_imports: list[str], project_name: str, dynamic_local_modules: set[str]
) -> list[str]:
    """
    Removes native libraries, the project itself, and dynamic local modules from the imports list.
    """
    native_libs = sys.stdlib_module_names
    clean_imports = []
    normalized_project = normalize_package(project_name)

    for imp in raw_imports:
        norm_imp = normalize_package(imp)

        # Filtro dinâmico da V2.0 ativado
        if (
            norm_imp in native_libs
            or norm_imp == normalized_project
            or norm_imp in dynamic_local_modules
        ):
            continue

        clean_imports.append(imp)

    return sorted(list(set(clean_imports)))


def filter_import_map(
    import_map: dict, project_name: str, dynamic_local_modules: set[str]
) -> dict:
    """
    Cleans the mapped imports dictionary, removing keys that
    belong to native libraries, the project itself, or dynamic local modules.
    """
    native_libs = sys.stdlib_module_names
    normalized_project = normalize_package(project_name)

    clean_map = {}
    for imp, files in import_map.items():
        norm_imp = normalize_package(imp)

        if (
            norm_imp in native_libs
            or norm_imp == normalized_project
            or norm_imp in dynamic_local_modules
        ):
            continue

        clean_map[imp] = files

    return clean_map
