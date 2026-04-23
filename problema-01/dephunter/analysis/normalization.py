"""
Package Name Normalization Module.

Responsible for standardizing library names (e.g., 'sklearn' to 'scikit-learn',
or removing uppercase letters) to ensure exact comparisons between analyzers.
"""

from dephunter.constants import PACKAGE_ALIASES


def normalize_package(name: str) -> str:
    """
    Standardizes the package name for safe comparisons.
    1. 'os.path' -> 'os'
    2. 'Pandas' -> 'pandas'
    3. 'sklearn' -> 'scikit-learn'
    """
    if not name:
        return ""

    base_name = name.split(".")[0].lower().strip().replace("-", "_")

    # Translates alias if it exists and ensures the output is ALWAYS lowercase
    return PACKAGE_ALIASES.get(base_name, base_name).lower().replace("-", "_")
