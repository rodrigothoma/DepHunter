"""
Project Structure Mapping Module.

Responsible for dynamically analyzing the project's file tree
to identify local modules and prevent them from being classified
as 'Ghost' dependencies.
"""

from pathlib import Path
from dephunter.analysis.normalization import normalize_package


def map_local_modules(
    source_files: list[str], project_name: str, declared_deps: list[str]
) -> set[str]:
    """
    Extracts the base names of all Python source files in the project.
    Applies double protection to prevent hiding the project itself or
    explicitly declared dependencies, avoiding False Zombies.
    """
    local_modules = set()
    shadowed_modules = set()
    normalized_project = normalize_package(project_name)
    normalized_declared = {normalize_package(dep) for dep in declared_deps}

    for file_path in source_files:
        path_obj = Path(file_path)
        name = path_obj.stem

        module_name = path_obj.parent.name if name == "__init__" else name

        if not module_name:
            continue

        norm_module = normalize_package(module_name)

        if norm_module == normalized_project:
            pass
        elif norm_module in normalized_declared:
            shadowed_modules.add(module_name)
        else:
            local_modules.add(module_name)

    return local_modules, shadowed_modules
