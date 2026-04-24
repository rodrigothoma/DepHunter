"""
Test module for the Analysis Pipeline.

Uses unit testing with mocks to isolate the pipeline orchestrator from the actual
analyzers, ensuring that the orchestration logic and data routing work correctly
without triggering real HTTP requests to PyPI or complex logic.
"""

from unittest.mock import patch
from dephunter.analysis.analysis_pipeline import run_analysis


@patch("dephunter.analysis.analysis_pipeline.analyze_outdated")
@patch("dephunter.analysis.analysis_pipeline.analyze_ghosts")
@patch("dephunter.analysis.analysis_pipeline.analyze_zombies")
@patch("dephunter.analysis.analysis_pipeline.filter_import_map")
@patch("dephunter.analysis.analysis_pipeline.analyze_native")
def test_run_analysis_orchestration(
        mock_analyze_native,
        mock_filter_import_map,
        mock_analyze_zombies,
        mock_analyze_ghosts,
        mock_analyze_outdated,
) -> None:
    """
    Test the happy path of the analysis orchestration.

    Ensures that the pipeline correctly receives the raw data, calls the cleaning
    functions with the new dynamic_local_modules parameter, and formats the final report.
    """
    # 1. ARRANGE
    mock_project_name = "DephunterTest"
    mock_declared_list = ["requests", "pandas", "flask"]
    mock_installed_dict = {"requests": "2.31.0", "pandas": "2.0.0", "flask": "3.0.0"}
    mock_used_raw = ["requests", "os", "sys", "my_local_module"]
    mock_import_map = {"requests": ["main.py"], "os": ["utils.py"]}

    # NEW: Setting up the mock data for the dynamic local modules
    mock_dynamic_local = {"my_local_module", "database_config"}

    # Configuring the mocks
    mock_analyze_native.return_value = ["requests"]
    mock_filter_import_map.return_value = {"requests": ["main.py"]}
    mock_analyze_zombies.return_value = ["pandas", "flask"]
    mock_analyze_ghosts.return_value = {}
    mock_analyze_outdated.return_value = [
        {"package": "requests", "current_version": "2.31.0", "latest_version": "2.32.0"}
    ]

    # 2. ACT
    result = run_analysis(
        project_name=mock_project_name,
        declared_dependencies_list=mock_declared_list,
        installed_versions_dict=mock_installed_dict,
        used_dependencies_raw=mock_used_raw,
        import_map=mock_import_map,
        dynamic_local_modules=mock_dynamic_local,  # Injecting the new parameter
    )

    # 3. ASSERT
    assert isinstance(result, dict)
    assert result["zombies"] == ["pandas", "flask"]
    assert result["ghosts"] == {}
    assert len(result["outdated"]) == 1

    # CRITICAL: Verifying if the pipeline passed the new parameter down to the cleaners
    mock_analyze_native.assert_called_once_with(
        mock_used_raw, mock_project_name, mock_dynamic_local
    )
    mock_filter_import_map.assert_called_once_with(
        mock_import_map, mock_project_name, mock_dynamic_local
    )

    mock_analyze_zombies.assert_called_once_with(
        mock_declared_list, mock_analyze_native.return_value
    )
    mock_analyze_ghosts.assert_called_once_with(
        mock_declared_list, mock_filter_import_map.return_value
    )
    mock_analyze_outdated.assert_called_once_with(mock_installed_dict)


@patch("dephunter.analysis.analysis_pipeline.analyze_outdated")
@patch("dephunter.analysis.analysis_pipeline.analyze_ghosts")
@patch("dephunter.analysis.analysis_pipeline.analyze_zombies")
@patch("dephunter.analysis.analysis_pipeline.filter_import_map")
@patch("dephunter.analysis.analysis_pipeline.analyze_native")
def test_run_analysis_with_pypi_failure(
        mock_analyze_native,
        mock_filter_import_map,
        mock_analyze_zombies,
        mock_analyze_ghosts,
        mock_analyze_outdated,
) -> None:
    """
    Test the Fault Tolerance of the pipeline (Sad Path).

    If the PyPI analyzer raises an Exception (e.g., network failure), the pipeline
    should catch it, set outdated to an empty list, and still return the zombies and ghosts.
    """
    # 1. ARRANGE
    mock_declared_list = ["requests"]
    mock_installed_dict = {"requests": "2.31.0"}
    mock_dynamic_local = set()

    mock_analyze_native.return_value = ["requests"]
    mock_filter_import_map.return_value = {"requests": ["main.py"]}
    mock_analyze_zombies.return_value = []
    mock_analyze_ghosts.return_value = {}

    # Force the PyPI mock to throw an error
    mock_analyze_outdated.side_effect = Exception("Connection Timeout with PyPI")

    # 2. ACT
    result = run_analysis(
        project_name="FaultToleranceTest",
        declared_dependencies_list=mock_declared_list,
        installed_versions_dict=mock_installed_dict,
        used_dependencies_raw=["requests"],
        import_map={"requests": ["main.py"]},
        dynamic_local_modules=mock_dynamic_local,
    )

    # 3. ASSERT
    assert result["zombies"] == []
    assert result["ghosts"] == {}
    assert result["outdated"] == []


@patch("dephunter.analysis.analysis_pipeline.analyze_outdated")
@patch("dephunter.analysis.analysis_pipeline.analyze_ghosts")
@patch("dephunter.analysis.analysis_pipeline.analyze_zombies")
@patch("dephunter.analysis.analysis_pipeline.filter_import_map")
@patch("dephunter.analysis.analysis_pipeline.analyze_native")
def test_run_analysis_with_empty_project(
        mock_analyze_native,
        mock_filter_import_map,
        mock_analyze_zombies,
        mock_analyze_ghosts,
        mock_analyze_outdated,
) -> None:
    """
    Test the Edge Case of a project with no external dependencies (Empty State).

    Ensures the pipeline can handle empty structures and sets without crashing.
    """
    # 1. ARRANGE
    mock_analyze_native.return_value = []
    mock_filter_import_map.return_value = {}
    mock_analyze_zombies.return_value = []
    mock_analyze_ghosts.return_value = {}
    mock_analyze_outdated.return_value = []

    # 2. ACT
    result = run_analysis(
        project_name="EmptyProject",
        declared_dependencies_list=[],
        installed_versions_dict={},
        used_dependencies_raw=[],
        import_map={},
        dynamic_local_modules=set(),
    )

    # 3. ASSERT
    assert result["zombies"] == []
    assert result["ghosts"] == {}
    assert result["outdated"] == []

    mock_analyze_zombies.assert_called_once_with([], [])
    mock_analyze_outdated.assert_called_once_with({})