"""
Tests for the Parsing Orchestration Module.
Ensures the pipeline correctly coordinates imports, dependencies,
and local module mapping.
"""

import pytest
from unittest.mock import patch
from dephunter.parsing.parsing_pipeline import run_parsing


@patch("dephunter.parsing.parsing_pipeline.process_all_imports")
@patch("dephunter.parsing.parsing_pipeline.process_all_dependencies")
@patch("dephunter.parsing.parsing_pipeline.map_local_modules")
def test_run_parsing_coordination(mock_mapper, mock_deps, mock_imports):
    """
    Ensures run_parsing calls all sub-modules and returns the expected structure.
    """
    # 1. Setup Mock data
    important_files = {
        "source_code": ["main.py", "utils.py"],
        "config": ["requirements.txt"],
    }

    mock_imports.return_value = {"requests": ["main.py"], "os": ["utils.py"]}
    mock_deps.return_value = ({"requests"}, {"requests": "2.31.0"}, "my_project")
    mock_mapper.return_value = ({"utils"}, {"shadowed_lib"})

    # 2. Execute pipeline
    result = run_parsing(important_files)

    # 3. Assertions (The "Feedback Standard")
    assert result["project_name"] == "my_project"
    assert "requests" in result["declared_deps"]
    assert result["installed_versions"]["requests"] == "2.31.0"
    assert "utils" in result["dynamic_local_modules"]
    assert "shadowed_lib" in result["shadowed_modules"]

    # Verify if all sub-functions were actually called
    mock_imports.assert_called_once()
    mock_deps.assert_called_once()
    mock_mapper.assert_called_once()


def test_run_parsing_empty_input():
    """
    Verifies that the pipeline handles empty file dictionaries without crashing.
    """
    # We patch only what's needed to avoid real file processing
    with patch(
        "dephunter.parsing.parsing_pipeline.process_all_imports", return_value={}
    ), patch(
        "dephunter.parsing.parsing_pipeline.process_all_dependencies",
        return_value=(set(), {}, "unknown"),
    ), patch(
        "dephunter.parsing.parsing_pipeline.map_local_modules",
        return_value=(set(), set()),
    ):

        result = run_parsing({})

        assert result["project_name"] == "unknown"
        assert len(result["import_map"]) == 0
        assert len(result["declared_deps"]) == 0
