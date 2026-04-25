"""
Pytest configuration and shared fixtures.
"""

import pytest

@pytest.fixture
def sample_analysis_results() -> dict:
    """
    Provides a standardized mock analysis dictionary for reporting tests.
    
    Includes all three categories (zombies, ghosts, outdated) with 
    different edge cases like connection errors and missing packages.
    Updated to match the enriched structure (US06) with PyPI metadata.
    """
    return {
        "zombies": [
            {
                "package": "flask",
                "upload_date": "2024-01-01T00:00:00",
                "size_bytes": 10240,
            },
            {
                "package": "black", 
                "upload_date": "N/A", 
                "size_bytes": 0
            },
        ],
        "ghosts": [
            {
                "package": "requests",
                "files": ["src/api.py", "src/main.py"],
                "upload_date": "2023-05-22T00:00:00",
                "size_bytes": 51200,
            },
            {
                "package": "pandas",
                "files": ["src/data_processing.py"],
                "upload_date": "2023-04-03T00:00:00",
                "size_bytes": 20480,
            },
        ],
        "outdated": [
            {
                "package": "numpy",
                "current_version": "1.20.0",
                "latest_version": "1.26.4",
                "upload_date": "2024-02-05T00:00:00",
                "size_bytes": 8192,
                "status": "outdated",
            },
            {
                "package": "internal-lib",
                "current_version": "1.0.0",
                "latest_version": "Not Found",
                "upload_date": "N/A",
                "size_bytes": 0,
                "status": "not_found",
            },
            {
                "package": "requests",
                "current_version": "2.20.0",
                "latest_version": "Error",
                "upload_date": "N/A",
                "size_bytes": 0,
                "status": "connection_error",
            },
        ],
    }