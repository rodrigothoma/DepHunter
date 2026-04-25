"""
Package Name Normalization Module.

Responsible for standardizing library names (e.g., 'sklearn' to 'scikit-learn',
or removing uppercase letters) to ensure exact comparisons between analyzers.
"""

from dephunter.constants import PACKAGE_ALIASES


def normalize_package(name: str) -> str:
    """
    Standardizes a package name for safe downstream comparisons.

    Applies the following transformations in order:
        1. Strips extras syntax:        'celery[redis]'       -> 'celery'
        2. Lowercases and strips:       'Pandas'              -> 'pandas'
        3. Replaces hyphens:            'python-dotenv'       -> 'python_dotenv'
        4. Resolves namespace aliases:  'google.cloud.storage'-> 'google_cloud_storage'
        5. Resolves known aliases:      'sklearn'             -> 'scikit_learn'
        6. Falls back to base segment:  'os.path'             -> 'os'

    Note: Namespace packages (e.g., 'google.cloud.storage') are resolved via
    PACKAGE_ALIASES using the full underscored key ('google_cloud_storage')
    before falling back to the base segment ('google').

    Args:
        name: The raw package or import name to normalize.

    Returns:
        The normalized package name as a lowercase, hyphen-free string,
        or an empty string if the input is empty.
    """
    if not name:
        return ""

    # Step 1-3: strip extras, lowercase, remove hyphens
    clean_name = name.split("[")[0].lower().strip().replace("-", "_")

    # Step 4: resolve namespace packages by replacing dots with underscores
    # (e.g., 'google.cloud.storage' -> 'google_cloud_storage')
    dotted_as_underscore = clean_name.replace(".", "_")
    if dotted_as_underscore in PACKAGE_ALIASES:
        return PACKAGE_ALIASES[dotted_as_underscore].lower().replace("-", "_")

    # Step 5: attempt full-name alias lookup
    if clean_name in PACKAGE_ALIASES:
        return PACKAGE_ALIASES[clean_name].lower().replace("-", "_")

    # Step 6: fall back to the top-level segment and try alias again
    base_name = clean_name.split(".")[0]
    return PACKAGE_ALIASES.get(base_name, base_name).lower().replace("-", "_")
