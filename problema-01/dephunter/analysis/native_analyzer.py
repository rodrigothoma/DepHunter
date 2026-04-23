import sys
from dephunter.analysis.normalization import normalize_package
from dephunter.constants import COMMON_LOCAL_MODULES


def analyze_native(raw_imports: list[str], project_name: str) -> list[str]:
    """
    Removes native libraries, the project itself, and common local files from the imports list.
    """
    native_libs = sys.stdlib_module_names
    clean_imports = []
    normalized_project = normalize_package(project_name)

    for imp in raw_imports:
        norm_imp = normalize_package(imp)

        # Ignora se for nativo, o próprio projeto, ou um arquivo local comum (heurística MVP)
        if (
            norm_imp in native_libs
            or norm_imp == normalized_project
            or norm_imp in COMMON_LOCAL_MODULES
        ):
            continue

        clean_imports.append(imp)

    return sorted(list(set(clean_imports)))


def filter_import_map(import_map: dict, project_name: str) -> dict:
    """
    Cleans the mapped imports dictionary, removing keys that
    belong to native libraries, the project itself, or common local files.
    """
    native_libs = sys.stdlib_module_names
    normalized_project = normalize_package(project_name)

    clean_map = {}
    for imp, files in import_map.items():
        norm_imp = normalize_package(imp)

        # Mesma regra de exclusão aqui
        if (
            norm_imp in native_libs
            or norm_imp == normalized_project
            or norm_imp in COMMON_LOCAL_MODULES
        ):
            continue

        clean_map[imp] = files

    return clean_map
