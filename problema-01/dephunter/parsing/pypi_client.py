"""
PyPI API Client Module.

As required to check for outdated versions, this script takes a library name (e.g., 'requests'),
connects to the official PyPI API (https://pypi.org/pypi/NAME/json) over the internet, and
returns the latest release version, date, and size in bytes. It does not read files, it only communicates with the external API.
"""

import requests
from typing import Optional
from dephunter.analysis.normalization import normalize_package

# This keeps a connection pool open,
# avoiding the cost of a TCP/TLS handshake on every request.
http_session = requests.Session()


def get_pypi_info(package_name: str) -> tuple[Optional[str], Optional[str], int]:
    """
    Queries the official PyPI API to extract the latest version, release date, and package size.

    Args:
        package_name (str): The original package name as declared in the project.

    Returns:
        tuple[Optional[str], Optional[str], int]: A tuple containing (latest_version, upload_date, size_bytes).
                                                  Returns (None, None, 0) if the package doesn't exist
                                                  or if there is a network failure.
    """
    normalized = normalize_package(package_name)

    # Creates a fallback that tries the normalized name first, and
    # if different from the original, appends the original to the queue for legacy PyPI packages.
    names_to_try = [normalized]
    if package_name not in names_to_try:
        names_to_try.append(package_name)

    for name in names_to_try:
        url = f"https://pypi.org/pypi/{name}/json"

        try:
            # Strict timeout inserted to ensure the main pipeline
            # doesn't hang indefinitely if the PyPI server becomes unstable.
            response = http_session.get(url, timeout=5)

            if response.status_code == 200:
                data = response.json()
                latest_version = data["info"]["version"]

                # Using '.get()' prevents the code from breaking
                # if the PyPI API returns empty "releases" for newly created packages.
                releases = data.get("releases", {}).get(latest_version, [])
                
                if releases:
                    upload_date = releases[0].get("upload_time", "N/A")
                    size_bytes = releases[0].get("size", 0)
                else:
                    upload_date = "N/A"
                    size_bytes = 0

                return latest_version, upload_date, size_bytes

        except requests.RequestException:
            # In case of local network or PyPI downtime,
            # aborts the current attempt and moves to the next name or ends the search.
            continue

    return None, None, 0


# ISOLATED TEST
if __name__ == "__main__":
    print("Starting PyPI connection test...")

    version, date, size = get_pypi_info("sklearn")

    if version:
        size_kb = size / 1024
        print(f"Success -> Version: {version} | Released: {date} | Size: {size_kb:.2f} KB")
    else:
        print("Library not found on the servers.")