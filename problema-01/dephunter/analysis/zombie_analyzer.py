"""
Zombie Dependencies Analysis Module.

Responsible for cross-referencing dependencies declared in configuration files
with the actual imports in the code to find unused packages.
"""

from dephunter.analysis.normalization import normalize_package


def analyze_zombies(
    declared_dependencies: list[str], used_imports: list[str]
) -> list[str]:
    """
    Identifies 'zombie' dependencies: packages that were declared,
    but NEVER imported in the source code.
    """

    # Maps normalized name -> original name
    declared_map = {normalize_package(dep): dep for dep in declared_dependencies}

    used_set = {normalize_package(imp) for imp in used_imports}

    # Comparison using normalized names
    zombies_normalized = set(declared_map.keys()) - used_set

    # Returns original names
    zombies = [declared_map[z] for z in zombies_normalized]

    return sorted(zombies)
