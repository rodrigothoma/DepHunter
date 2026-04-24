"""
Dependency Analysis Pipeline.

Orchestrates the analysis by cross-referencing raw data extracted from Parsing
to identify zombie, ghost, and outdated dependencies, filtering out native
libraries, the project itself, and dynamic local modules.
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
) -> dict[str, list]:
    """
    Orchestrates the entire dependency analysis stage of the project.
    """
    # 0. Data Preparation
    print("🧹 0. Cleaning native and local imports...")
    clean_used_dependencies = analyze_native(
        used_dependencies_raw, project_name, dynamic_local_modules
    )
    clean_import_map = filter_import_map(
        import_map, project_name, dynamic_local_modules
    )

    # 1. Zombie Analysis (Identificação + Enriquecimento)
    print("🧟 1. Hunting for Zombie packages...")
    raw_zombies = analyze_zombies(declared_dependencies_list, clean_used_dependencies)
    zombies = []
    for z_pkg in raw_zombies:
        _, date, size = get_pypi_info(z_pkg)
        zombies.append({
            "package": z_pkg,
            "upload_date": date,
            "size_bytes": size
        })

    # 2. Ghost Analysis (Identificação + Enriquecimento)
    print("👻 2. Searching for Ghost packages...")
    raw_ghosts = analyze_ghosts(declared_dependencies_list, clean_import_map)
    ghosts = []
    for g_pkg, files in raw_ghosts.items():
        _, date, size = get_pypi_info(g_pkg)
        ghosts.append({
            "package": g_pkg,
            "files": files,
            "upload_date": date,
            "size_bytes": size
        })

    # 3. Outdated Analysis
    print("⏳ 3. Checking for Outdated packages...")
    try:
        outdated = analyze_outdated(installed_versions_dict)
    except Exception as error:
        print(f"Warning: Connection error with PyPI ({error})")
        outdated = []

    print("✅ Analysis finished successfully!\n")

    return {"zombies": zombies, "ghosts": ghosts, "outdated": outdated}