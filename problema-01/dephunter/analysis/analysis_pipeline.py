"""
Dependency Analysis Pipeline.

Orchestrates the analysis by cross-referencing raw data extracted from Parsing
to identify zombie, ghost, and outdated dependencies, filtering out native
libraries, the project itself, and dynamic local modules.
"""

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
) -> dict[str, list | dict]:
    """
    Orchestrates the entire dependency analysis stage of the project.

    Receives raw data from the Parsing module, cleans the imports
    (removing native libraries, the project itself, and local modules),
    and triggers the analyzers to generate the final report data.

    Args:
        project_name (str): Name of the project being analyzed.
        declared_dependencies_list (list[str]): List of all package names declared in the config files.
        installed_versions_dict (dict[str, str]): Dictionary with installed versions (package -> version).
        used_dependencies_raw (list[str]): List of all imports found in the source code.
        import_map (dict[str, list[str]]): Mapping of each import to the list of files where it was found.
        dynamic_local_modules (set[str]): Dynamically mapped local files to avoid false ghosts.

    Returns:
        dict[str, list | dict]: Dictionary containing the analysis results structured by keys:
                                'zombies' (list), 'ghosts' (dict), and 'outdated' (list).
    """
    # 0. Data Preparation
    print("🧹 0. Cleaning native and local imports...")
    clean_used_dependencies = analyze_native(
        used_dependencies_raw, project_name, dynamic_local_modules
    )
    clean_import_map = filter_import_map(
        import_map, project_name, dynamic_local_modules
    )

    # 1. Zombie Analysis
    print("🧟 1. Hunting for Zombie packages...")
    zombies = analyze_zombies(declared_dependencies_list, clean_used_dependencies)

    # 2. Ghost Analysis
    print("👻 2. Searching for Ghost packages...")
    ghosts = analyze_ghosts(declared_dependencies_list, clean_import_map)

    # 3. Outdated Analysis (Now with Fault Tolerance!)
    print("⏳ 3. Checking for Outdated packages...")
    try:
        outdated = analyze_outdated(installed_versions_dict)
    except Exception as e:
        # If the analyzer completely crashes (e.g., PyPI is down), we catch the
        # exception and return an empty list so the rest of the app doesn't break.
        print(f"⚠️ Warning: Outdated analysis failed: {e}")
        outdated = []

    print("✅ Analysis finished successfully!\n")

    return {"zombies": zombies, "ghosts": ghosts, "outdated": outdated}
