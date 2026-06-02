"""
Module for Ghost Dependencies Analysis.

Responsible for finding packages that are imported and used in the code,
but are NOT declared in the project's configuration files.
"""

from dephunter.analysis.normalization import normalize_package


def analyze_ghosts(declared_dependencies: list[str], import_map: dict[str, set[str]]) -> dict[str, list[str]]:
    """
    Identifies 'ghost' dependencies using normalized names to avoid false positives.

    Args:
        declared_dependencies (list[str]): List of packages declared in config files.
        import_map (dict[str, set[str]]): Dictionary mapping raw imports to the set of files where they appear.

    Returns:
        dict[str, list[str]]: Dictionary mapping the normalized ghost package name to a sorted list of files.
    """
    declared_normalized = {normalize_package(dep) for dep in declared_dependencies}
    
    ghost_report: dict[str, set[str]] = {}

    for raw_imp, files in import_map.items():
        normalized_imp = normalize_package(raw_imp)
        
        if normalized_imp not in declared_normalized:
            if normalized_imp not in ghost_report:
                ghost_report[normalized_imp] = set()
            
            ghost_report[normalized_imp].update(files)

    return {ghost: sorted(list(files)) for ghost, files in ghost_report.items()}

