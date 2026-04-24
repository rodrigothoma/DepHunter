"""
Dependency Analysis Pipeline.

Orchestrates the analysis by cross-referencing raw data extracted from the
parsing stage to identify zombie, ghost, and outdated dependencies, filtering
out native libraries, the project itself, and dynamic local modules.
"""

from dephunter.parsing.pypi_client import get_pypi_info
from dephunter.analysis.zombie_analyzer import analyze_zombies
from dephunter.analysis.ghost_analyzer import analyze_ghosts
from dephunter.analysis.outdate_analyzer import analyze_outdated
from dephunter.analysis.native_analyzer import analyze_native, filter_import_map


def run_analysis(
    project_name: str,
    declared_dependencies_list: list[str],
    installed_versions_dict: dict[str, str],
    used_dependencies_raw: list[str],
    import_map: dict[str, list[str]],
    dynamic_local_modules: set[str],
) -> dict[str, list[dict]]:
    """
    Orchestrates the entire dependency analysis stage of the pipeline.

    Cleans native and local imports, then runs the three analyzers in sequence
    (zombie, ghost, outdated). Zombie and ghost results are enriched with PyPI
    metadata (upload date and size) before being returned.

    Args:
        project_name: Name of the project being analyzed, used to filter
                      self-imports from the dependency graph.
        declared_dependencies_list: Packages declared in configuration files
                                    (requirements.txt, pyproject.toml, etc.).
        installed_versions_dict: Mapping of package names to their installed
                                 version strings (e.g., {'requests': '2.31.0'}).
        used_dependencies_raw: Raw list of import names found in source code,
                                before native/local filtering.
        import_map: Mapping of package names to the list of files that import them.
        dynamic_local_modules: Local module names detected at runtime to suppress
                                false positive ghost reports.

    Returns:
        A dictionary with three keys:
            - 'zombies' (list[dict]): Packages declared but never imported,
              each with 'package', 'upload_date', and 'size_bytes'.
            - 'ghosts' (list[dict]): Packages imported but not declared,
              each with 'package', 'files', 'upload_date', and 'size_bytes'.
            - 'outdated' (list[dict]): Packages with newer versions available on PyPI,
              as returned by analyze_outdated().
    """
    print("0. Cleaning native and local imports...")
    clean_used_dependencies = analyze_native(
        used_dependencies_raw, project_name, dynamic_local_modules
    )
    clean_import_map = filter_import_map(
        import_map, project_name, dynamic_local_modules
    )

    print("1. Hunting for Zombie packages...")
    raw_zombies = analyze_zombies(declared_dependencies_list, clean_used_dependencies)
    zombies: list[dict] = []
    for pkg in raw_zombies:
        _, upload_date, size_bytes = get_pypi_info(pkg)
        zombies.append(
            {
                "package": pkg,
                "upload_date": upload_date,
                "size_bytes": size_bytes,
            }
        )

    print("2. Searching for Ghost packages...")
    raw_ghosts = analyze_ghosts(declared_dependencies_list, clean_import_map)
    ghosts: list[dict] = []
    for pkg, files in raw_ghosts.items():
        _, upload_date, size_bytes = get_pypi_info(pkg)
        ghosts.append(
            {
                "package": pkg,
                "files": files,
                "upload_date": upload_date,
                "size_bytes": size_bytes,
            }
        )

    print("3. Checking for Outdated packages...")
    try:
        outdated = analyze_outdated(installed_versions_dict)
    except Exception as error:
        print(f"Warning: PyPI connection error — {error}")
        outdated = []

    print("Analysis finished successfully.")

    return {"zombies": zombies, "ghosts": ghosts, "outdated": outdated}
