"""
PyPI API Client Module.

Queries the official PyPI JSON API for a given package name and returns
the latest release version, upload date, and package size in bytes.
Does not read local files — only communicates with the external PyPI API.
"""

import requests
from typing import Optional
from dephunter.analysis.normalization import normalize_package

# Reuse a single session across all requests to avoid the overhead
# of a new TCP/TLS handshake on every call.
http_session = requests.Session()


def get_pypi_info(package_name: str) -> tuple[Optional[str], Optional[str], int]:
    """
    Queries the official PyPI API to retrieve the latest version, release date,
    and package size for a given package.

    Normalizes the package name before querying and falls back to the original
    name if the normalized lookup fails, to handle legacy PyPI package names.

    Args:
        package_name: The package name as declared in the project (e.g., 'sklearn').

    Returns:
        A tuple of (latest_version, upload_date, size_bytes):
            - latest_version (str | None): The latest version string, or None on failure.
            - upload_date (str | None): ISO 8601 upload timestamp, or None on failure.
            - size_bytes (int): Package size in bytes, or 0 if unavailable.
        Returns (None, None, 0) if the package is not found or a network error occurs.
    """
    normalized = normalize_package(package_name)

    # Try the normalized name first; fall back to the original for legacy packages.
    names_to_try = [normalized]
    if package_name not in names_to_try:
        names_to_try.append(package_name)

    for name in names_to_try:
        url = f"https://pypi.org/pypi/{name}/json"

        try:
            # Strict timeout to prevent the pipeline from hanging
            # if the PyPI server becomes slow or unresponsive.
            response = http_session.get(url, timeout=5)

            if response.status_code == 200:
                data = response.json()
                latest_version = data["info"]["version"]

                # Use .get() to handle newly published packages that may
                # not yet have release file entries in the PyPI API response.
                releases = data.get("releases", {}).get(latest_version, [])

                if releases:
                    upload_date = releases[0].get("upload_time") or "N/A"
                    size_bytes = releases[0].get("size") or 0
                else:
                    upload_date = "N/A"
                    size_bytes = 0

                return latest_version, upload_date, size_bytes

        except requests.RequestException:
            # On network failure or timeout, skip to the next name candidate.
            continue

    return None, None, 0


# ISOLATED TEST
if __name__ == "__main__":
    print("Starting PyPI connection test...")

    version, date, size = get_pypi_info("sklearn")

    if version:
        size_kb = size / 1024
        print(
            f"Success -> Version: {version} | Released: {date} | Size: {size_kb:.2f} KB"
        )
    else:
        print("Library not found on PyPI.")
