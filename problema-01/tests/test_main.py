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
        "ghosts": {},
        "outdated": []
    }

    final_report = run_dephunter("fake_project.zip", custom_paths_to_ignore=[".venv"])

    mock_ingest.assert_called_once_with("fake_project.zip", custom_paths_to_ignore=[".venv"])
    mock_parse.assert_called_once_with({"requirements": ["fake_req.txt"]})
    
    assert "shadowed_modules" in final_report

    assert set(final_report["shadowed_modules"]) == {"math", "json"}