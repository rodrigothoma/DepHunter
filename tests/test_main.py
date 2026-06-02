"""
Tests for the main pipeline orchestrator.
"""

from unittest.mock import patch
from main import run_dephunter


@patch("main.run_analysis")
@patch("main.run_parsing")
@patch("main.run_ingestion")
def test_run_dephunter_orchestration(mock_ingest, mock_parse, mock_analyze):
    """
    Ensures that the main pipeline correctly calls the three sub-modules
    and properly injects the shadowed_modules into the final report.
    """
    mock_ingest.return_value = {"requirements": ["fake_req.txt"]}
    
    mock_parse.return_value = {
        "project_name": "Test_Project",
        "declared_deps": ["flask"],
        "installed_versions": {"flask": "2.0"},
        "raw_imports": ["flask", "os"],
        "import_map": {"flask": ["src/api.py"]},
        "shadowed_modules": {"math", "json"}
    }
    
    mock_analyze.return_value = {
        "zombies": [],
        "ghosts": [],
        "outdated": []
    }

    final_report = run_dephunter("fake_project.zip", custom_paths_to_ignore=[".venv"])

    mock_ingest.assert_called_once_with("fake_project.zip", custom_paths_to_ignore=[".venv"])
    mock_parse.assert_called_once_with({"requirements": ["fake_req.txt"]})
    
    assert "shadowed_modules" in final_report
    assert set(final_report["shadowed_modules"]) == {"math", "json"}


@patch("main.run_analysis")
@patch("main.run_parsing")
@patch("main.run_ingestion")
def test_run_dephunter_cli_output_safety(mock_ingest, mock_parse, mock_analyze):
    """
    Simulates a full report with enriched metadata to ensure that the CLI 
    print logic inside main.py does not raise any KeyErrors or formatting errors.
    """
    mock_ingest.return_value = {"source_code": ["main.py"]}
    mock_parse.return_value = {
        "project_name": "Full_Project",
        "declared_deps": [],
        "installed_versions": {},
        "raw_imports": [],
        "import_map": {},
        "shadowed_modules": set()
    }
    
    mock_analyze.return_value = {
        "zombies": [
            {"package": "pandas", "upload_date": "2023-01-01T00:00", "size_bytes": 10240}
        ],
        "ghosts": [
            {"package": "requests", "files": ["main.py"], "upload_date": "2024-02-01T00:00", "size_bytes": 5120}
        ],
        "outdated": [
            {"package": "numpy", "current_version": "1.0", "latest_version": "2.0", "upload_date": "2024-03-01T00:00", "status": "outdated"},
            {"package": "fake-lib", "current_version": "1.0", "latest_version": "Error", "upload_date": "N/A", "status": "connection_error"}
        ]
    }

    final_report = run_dephunter("fake.zip")
    
    assert len(final_report["zombies"]) == 1
    assert len(final_report["ghosts"]) == 1
    assert len(final_report["outdated"]) == 2