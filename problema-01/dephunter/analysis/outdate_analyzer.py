"""
Outdated Dependencies Analysis Module.

Responsible for querying the PyPI API and checking whether local
project dependency versions are obsolete compared to the latest releases.
"""

import logging
from packaging.version import parse
from dephunter.parsing.pypi_client import get_pypi_info

logger = logging.getLogger(__name__)


def analyze_outdated(local_dependencies: dict[str, str]) -> list[dict]:
    """
    Cross-references local dependency versions against PyPI to detect outdated packages.

    Skips packages with unknown versions. For each remaining package, queries
    PyPI for the latest version, release date, and size, then compares versions
    using PEP 440-compliant parsing to avoid string comparison errors.

    Args:
        local_dependencies: A dictionary mapping package names to their
                            currently installed version strings.

    Returns:
        A list of dictionaries describing outdated or unreachable packages.
        Each entry contains:
            - 'package' (str): The package name.
            - 'current_version' (str): The locally installed version.
            - 'latest_version' (str): The latest version on PyPI, or 'Error'/'Not Found'.
            - 'upload_date' (str): ISO 8601 release timestamp, or 'N/A'.
            - 'size_bytes' (int): Package size in bytes, or 0.
            - 'status' (str): One of 'outdated', 'not_found', or 'connection_error'.
    """
    outdated_packages: list[dict] = []

    for package_name, current_version in local_dependencies.items():
        if current_version in ["Unknown", "Desconhecida"]:
            continue

        try:
            latest_version, upload_date, size_bytes = get_pypi_info(package_name)
        except Exception as e:
            logger.warning(f"Connection error for {package_name}: {e}")
            outdated_packages.append(
                {
                    "package": package_name,
                    "current_version": current_version,
                    "latest_version": "Error",
                    "upload_date": "N/A",
                    "size_bytes": 0,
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
                    "size_bytes": 0,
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
                    "size_bytes": size_bytes,
                    "status": "outdated",
                }
            )

    return outdated_packages
