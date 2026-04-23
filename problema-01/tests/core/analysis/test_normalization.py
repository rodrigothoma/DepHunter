"""
Tests for the Package Name Normalization module.
"""

from dephunter.analysis.normalization import normalize_package


def test_normalize_package_lowercase_and_strip():
    """Garante que a função remove espaços e converte para minúsculo."""
    assert normalize_package("  Pandas  ") == "pandas"
    assert normalize_package("REQUESTS") == "requests"


def test_normalize_package_submodules():
    """Garante que sub-módulos são cortados, mantendo apenas a base."""
    assert normalize_package("os.path") == "os"
    assert normalize_package("urllib.request") == "urllib"


def test_normalize_package_aliases():
    """Garante que os apelidos (aliases) são traduzidos corretamente."""
    # Assumindo que a constante PACKAGE_ALIASES tem {"sklearn": "scikit-learn", "yaml": "PyYAML"}
    assert normalize_package("sklearn") == "scikit_learn"
    assert normalize_package("yaml") == "pyyaml"

def test_normalize_package_dashes_to_underscores():
    assert normalize_package("Flask-RESTful") == "flask_restful"
    assert normalize_package("beautiful-soup4") == "beautiful_soup4"


def test_normalize_empty_package():
    """Garante que strings vazias não quebram o sistema."""
    assert normalize_package("") == ""
    assert normalize_package(None) == ""  # Caso a tipagem falhe e passe um None
