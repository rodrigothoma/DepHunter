"""
Tests for the Package Name Normalization module.
"""

from dephunter.analysis.normalization import normalize_package


def test_normalize_package_lowercase_and_strip():
    """Ensures the function removes spaces and converts to lowercase."""
    assert normalize_package("  Pandas  ") == "pandas"
    assert normalize_package("REQUESTS") == "requests"


def test_normalize_package_submodules():
    """Ensures submodules are truncated, keeping only the base package."""
    assert normalize_package("os.path") == "os"
    assert normalize_package("urllib.request") == "urllib"


def test_normalize_package_aliases():
<<<<<<< HEAD:problema-01/tests/core/test_normalization.py
    """Ensures aliases are translated correctly."""
    # Assuming the PACKAGE_ALIASES constant contains {"sklearn": "scikit-learn", "yaml": "PyYAML"}
=======
    """Garante que os apelidos (aliases) são traduzidos corretamente."""
    # Assumindo que a constante PACKAGE_ALIASES tem {"sklearn": "scikit-learn", "yaml": "PyYAML"}
>>>>>>> 91f64bc7b67d9f54c1f34c1dba17fcbde44b5c7b:problema-01/tests/core/analysis/test_normalization.py
    assert normalize_package("sklearn") == "scikit_learn"
    assert normalize_package("yaml") == "pyyaml"

def test_normalize_package_dashes_to_underscores():
    assert normalize_package("Flask-RESTful") == "flask_restful"
    assert normalize_package("beautiful-soup4") == "beautiful_soup4"


def test_normalize_empty_package():
    """Ensures empty strings do not break the system."""
    assert normalize_package("") == ""
    assert normalize_package(None) == ""  # In case typing fails and passes a None


def test_normalize_package_with_extras():
    """Ensures optional dependencies in brackets (extras) are ignored."""
    assert normalize_package("celery[redis]") == "celery"
    assert normalize_package("uvicorn[standard]") == "uvicorn"
    assert normalize_package("requests[security]") == "requests"


def test_normalize_package_hyphens_to_underscores():
    """Ensures hyphens are converted to underscores to prevent False Zombies."""
    assert normalize_package("python-dotenv") == "python_dotenv"
    assert normalize_package("scikit-learn") == "scikit_learn"
    assert normalize_package("typing-extensions") == "typing_extensions"
