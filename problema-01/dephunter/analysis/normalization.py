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
    4. 'celery[redis]' -> 'celery'
    5. 'python-dotenv' -> 'python_dotenv'
    """
    if not name:
        return ""

    clean_name = name.split("[")[0].lower().strip().replace("-", "_")

    if clean_name in PACKAGE_ALIASES:
        return PACKAGE_ALIASES[clean_name].lower().replace("-", "_")

    base_name = clean_name.split(".")[0]
    return PACKAGE_ALIASES.get(base_name, base_name).lower().replace("-", "_")
