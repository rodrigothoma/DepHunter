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
    """
    return {
        "zombies": ["flask", "black"],
        "ghosts": {
            "requests": ["src/api.py", "src/main.py"],
            "pandas": ["src/data_processing.py"]
        },
        "outdated": [
            {
                "package": "numpy",
                "current_version": "1.20.0",
                "latest_version": "1.26.4",
                "status": "outdated"
            },
            {
                "package": "internal-lib",
                "status": "not_found"
            },
            {
                "package": "requests",
                "status": "connection_error"
            }
        ]
    }