from dephunter.constants import PACKAGE_ALIASES


def normalize_package(name: str) -> str:
    return PACKAGE_ALIASES.get(name, name)
