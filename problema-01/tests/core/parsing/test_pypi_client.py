"""
Tests for the PyPI Client module.

Validates API communication using mocks to ensure offline compatibility.
All assertions account for the three-value return signature:
(latest_version, upload_date, size_bytes).
"""

import requests
from unittest.mock import MagicMock, patch
from dephunter.parsing.pypi_client import get_pypi_info


@patch("dephunter.parsing.pypi_client.http_session")
def test_get_pypi_info_success(mock_session):
    """Ensures version, date, and size are correctly extracted on a 200 OK response."""
    mock_response = MagicMock()
    mock_response.status_code = 200
    mock_response.json.return_value = {
        "info": {"version": "2.1.0"},
        "releases": {"2.1.0": [{"upload_time": "2024-01-01T10:00:00", "size": 51200}]},
    }
    mock_session.get.return_value = mock_response

    version, date, size = get_pypi_info("requests")

    assert version == "2.1.0"
    assert date == "2024-01-01T10:00:00"
    assert size == 51200
    mock_session.get.assert_called_with(
        "https://pypi.org/pypi/requests/json", timeout=5
    )


@patch("dephunter.parsing.pypi_client.http_session")
def test_get_pypi_info_package_not_found(mock_session):
    """Ensures (None, None, 0) is returned when the package does not exist (404)."""
    mock_response = MagicMock()
    mock_response.status_code = 404
    mock_session.get.return_value = mock_response

    version, date, size = get_pypi_info("non_existent_package")

    assert version is None
    assert date is None
    assert size == 0


@patch("dephunter.parsing.pypi_client.http_session")
def test_get_pypi_info_network_error(mock_session):
    """Handles network connection failures or timeouts gracefully."""
    mock_session.get.side_effect = requests.RequestException("Connection Timeout")

    version, date, size = get_pypi_info("any-package")

    assert version is None
    assert date is None
    assert size == 0


@patch("dephunter.parsing.pypi_client.http_session")
def test_get_pypi_info_empty_releases(mock_session):
    """Verify handling of packages with version info but no release file entries."""
    mock_response = MagicMock()
    mock_response.status_code = 200
    mock_response.json.return_value = {
        "info": {"version": "1.0.0"},
        "releases": {},
    }
    mock_session.get.return_value = mock_response

    version, date, size = get_pypi_info("new-package")

    assert version == "1.0.0"
    assert date == "N/A"
    assert size == 0
