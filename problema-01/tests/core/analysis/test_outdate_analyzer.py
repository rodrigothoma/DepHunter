"""
Tests for the Outdated Dependencies Analyzer.

All get_pypi_info mocks return a three-value tuple
(latest_version, upload_date, size_bytes) matching the current signature.
"""

from unittest.mock import patch
from dephunter.analysis.outdate_analyzer import analyze_outdated


@patch("dephunter.analysis.outdate_analyzer.get_pypi_info")
def test_analyze_outdated_finds_obsolete_package(mock_get_pypi):
    """Ensures an older local version is flagged as outdated."""
    local_deps = {"requests": "2.20.0"}
    mock_get_pypi.return_value = ("2.31.0", "2023-05-22T00:00:00", 102400)

    result = analyze_outdated(local_deps)

    assert len(result) == 1
    assert result[0]["package"] == "requests"
    assert result[0]["status"] == "outdated"
    assert result[0]["latest_version"] == "2.31.0"
    assert result[0]["upload_date"] == "2023-05-22T00:00:00"
    assert result[0]["size_bytes"] == 102400


@patch("dephunter.analysis.outdate_analyzer.get_pypi_info")
def test_analyze_outdated_ignores_updated_package(mock_get_pypi):
    """Ensures up-to-date packages are not included in the results."""
    local_deps = {"pandas": "2.0.0"}
    mock_get_pypi.return_value = ("2.0.0", "2023-04-03T00:00:00", 20480)

    result = analyze_outdated(local_deps)

    assert len(result) == 0


def test_analyze_outdated_skips_unknown_versions():
    """Ensures packages with unknown versions are skipped without calling the API."""
    local_deps = {"flask": "Unknown", "django": "Desconhecida"}

    result = analyze_outdated(local_deps)

    assert len(result) == 0


@patch("dephunter.analysis.outdate_analyzer.get_pypi_info")
def test_analyze_outdated_handles_package_not_found(mock_get_pypi):
    """Sad path: packages absent from PyPI receive 'not_found' status."""
    local_deps = {"fake_internal_package": "1.0.0"}
    mock_get_pypi.return_value = (None, None, 0)

    result = analyze_outdated(local_deps)

    assert len(result) == 1
    assert result[0]["status"] == "not_found"
    assert result[0]["latest_version"] == "Not Found"
    assert result[0]["size_bytes"] == 0


@patch("dephunter.analysis.outdate_analyzer.get_pypi_info")
def test_analyze_outdated_handles_connection_error(mock_get_pypi):
    """Ensures an API exception is caught and reported as 'connection_error'."""
    local_deps = {"requests": "2.20.0"}
    mock_get_pypi.side_effect = Exception("Timeout PyPI")

    result = analyze_outdated(local_deps)

    assert len(result) == 1
    assert result[0]["status"] == "connection_error"
    assert result[0]["latest_version"] == "Error"
