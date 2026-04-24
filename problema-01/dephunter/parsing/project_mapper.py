"""
Project Structure Mapping Module.

Responsible for dynamically analyzing the project's file tree
to identify local modules and prevent them from being classified
as 'Ghost' dependencies. Supports Python 3.3+ Namespace Packages
and dynamic directory exclusion.
"""

from pathlib import Path
from dephunter.analysis.normalization import normalize_package


def map_local_modules(
    source_files: list[str],
    project_name: str,
    declared_deps: list[str],
    paths_to_ignore: list[str] | None = None,
) -> tuple[set[str], set[str]]:
    """
    Extracts the base names of all Python source files and their parent
    directories in the project to support Implicit Namespace Packages.
    Dynamically skips directories specified by the user.
    """
    local_modules = set()
    shadowed_modules = set()
    normalized_project = normalize_package(project_name)
    normalized_declared = {normalize_package(dep) for dep in declared_deps}

    dirs_to_skip = {"src", "tests", ".", "", *(paths_to_ignore or [])}

    for file_path in source_files:
        path_obj = Path(file_path)

        names_to_check = []

        if path_obj.stem != "__init__":
            names_to_check.append(path_obj.stem)

        parent_name = path_obj.parent.name
        # Using the dynamic set to filter out noise
        if parent_name and parent_name not in dirs_to_skip:
            names_to_check.append(parent_name)

        for module_name in names_to_check:
            norm_module = normalize_package(module_name)

            if norm_module == normalized_project:
                continue
            elif norm_module in normalized_declared:
                shadowed_modules.add(module_name)
            else:
                local_modules.add(module_name)

    return local_modules, shadowed_modules
