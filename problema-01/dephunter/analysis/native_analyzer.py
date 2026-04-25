"""
Native and Project Imports Filtering Module.

Responsible for cleaning the raw imports list by removing entries that belong
to the Python standard library, the analyzed project's own name, or dynamically
mapped local modules — preventing false positives in the zombie and ghost analyzers.
"""

import sys
from dephunter.analysis.normalization import normalize_package


def analyze_native(
    raw_imports: list[str],
    project_name: str,
    dynamic_local_modules: set[str],
) -> list[str]:
    """
    Filters native, self, and local imports from a raw import list.

    Normalizes each import name before comparison to handle casing and
    aliasing differences (e.g., 'PIL' -> 'pillow').

    Args:
        raw_imports: The unfiltered list of import names extracted from source code.
        project_name: The name of the project being analyzed, used to suppress
                      self-imports from the dependency graph.
        dynamic_local_modules: A set of local module names detected at runtime
                               to avoid false ghost reports.

    Returns:
        A sorted, deduplicated list of import names with native, self,
        and local entries removed.
    """
    native_libs = sys.stdlib_module_names
    normalized_project = normalize_package(project_name)
    normalized_local_modules = {normalize_package(m) for m in dynamic_local_modules}
    clean_imports = []

    for imp in raw_imports:
        norm_imp = normalize_package(imp)

        if (
            norm_imp in native_libs
            or norm_imp == normalized_project
            or norm_imp in normalized_local_modules
            or imp.startswith("_")
        ):
            continue

        clean_imports.append(imp)

    return sorted(list(set(clean_imports)))


def filter_import_map(
    import_map: dict[str, set[str]],
    project_name: str,
    dynamic_local_modules: set[str],
) -> dict[str, set[str]]:
    """
    Filters native, self, and local imports from an import map dictionary.

    Mirrors the logic of analyze_native but operates on the file-keyed
    import map used for ghost detection.

    Args:
        import_map: A dictionary mapping import names to the set of files
                    that contain that import.
        project_name: The name of the project being analyzed.
        dynamic_local_modules: A set of local module names to exclude.

    Returns:
        A filtered copy of import_map with native, self, and local
        import keys removed.
    """
    native_libs = sys.stdlib_module_names
    normalized_project = normalize_package(project_name)
    normalized_local_modules = {normalize_package(m) for m in dynamic_local_modules}

    clean_map: dict[str, list[str]] = {}
    for imp, files in import_map.items():
        norm_imp = normalize_package(imp)

        if (
            norm_imp in native_libs
            or norm_imp == normalized_project
            or norm_imp in normalized_local_modules
            or imp.startswith("_")
        ):
            continue

        clean_map[imp] = files

    return clean_map
