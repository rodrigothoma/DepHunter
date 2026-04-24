"""
Outdated Dependencies Analysis Module.

Responsible for querying the PyPI API and checking if the local
project dependency versions are obsolete compared to the latest releases.
"""

import logging
from packaging.version import parse
from dephunter.parsing.pypi_client import get_pypi_info

logger = logging.getLogger(__name__)

def analyze_outdated(local_dependencies: dict) -> list:
    """
    Cross-references local dependency versions with PyPI data.
    
    Args:
        local_dependencies (dict[str, str]): A dictionary mapping package names to their local versions.
        
    Returns:
        list[dict[str, Any]]: A list of dictionaries containing details about outdated or problematic packages.
    """
    outdated_packages = []

    for package_name, current_version in local_dependencies.items():
        if current_version in ["Unknown", "Desconhecida"]:
            continue

        try:
            # Captura os 3 valores retornados pelo novo pypi_client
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

        # Comparação robusta de versões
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