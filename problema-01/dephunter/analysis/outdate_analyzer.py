"""
Outdated Dependencies Analysis Module.

Responsible for querying the PyPI API and checking if the local
project dependency versions are obsolete compared to the latest releases.
"""

from packaging.version import parse
from dephunter.parsing.pypi_client import get_pypi_info


def analyze_outdated(local_dependencies: dict) -> list:
    """
    Cross-references local dependency versions with PyPI data.
    Ignores packages with undefined versions ("Unknown" or "Desconhecida").
    """
    outdated_packages = []

    for package_name, current_version in local_dependencies.items():
        if current_version in ["Unknown", "Desconhecida"]:
            continue  # Skip this package because we can't compare it

        # Safety net: tries to query PyPI, if it fails, standardizes the error!
        try:
            latest_version, upload_date = get_pypi_info(package_name)
        except Exception as e:
            print(f"Connection error for {package_name}: {e}")
            outdated_packages.append(
                {
                    "package": package_name,
                    "current_version": current_version,
                    "latest_version": "Error",
                    "upload_date": "N/A",
                    "status": "connection_error",
                }
            )
            continue

        if not latest_version:
            outdated_packages.append(
                {
                    "package": package_name,
                    "current_version": current_version,
                    "latest_version": "Not Found",
                    "upload_date": "N/A",
                    "status": "not_found",
                }
            )
            continue

        if parse(current_version) < parse(latest_version):
            outdated_packages.append(
                {
                    "package": package_name,
                    "current_version": current_version,
                    "latest_version": latest_version,
                    "upload_date": upload_date,
                    "status": "outdated",
                }
            )

    return outdated_packages
