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

        # Rede de proteção: tenta consultar o PyPI, se falhar ou cair, avisa a tela!
        try:
            latest_version, upload_date = get_pypi_info(package_name)
        except Exception as e:
            print(f"Connection error for {package_name}: {e}")
            outdated_packages.append({"package": package_name, "status": "erro_conexao"})
            continue

        if not latest_version:
            outdated_packages.append({"package": package_name, "status": "not_found"})
            continue

        if parse(current_version) < parse(latest_version):
            outdated_packages.append(
                {
                    "package": package_name,
                    "current_version": current_version,
                    "latest_version": latest_version,
                    "upload_date": upload_date,
                }
            )

    return outdated_packages


if __name__ == "__main__":
    # Manual test to see if the magic happens
    test_deps = {"requests": "2.20.0"}

    print("\n🚀 Starting version analyzer test...")
    results = analyze_outdated(test_deps)

    if results:
        print(f"✅ Success! Found: {results}")
    else:
        print("🤔 No outdated packages or connection error.")