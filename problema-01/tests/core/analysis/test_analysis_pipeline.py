"""
Test module for the Analysis Pipeline.

Uses unit testing with mocks to isolate the pipeline orchestrator from the actual
analyzers, ensuring that the orchestration logic and data routing work correctly
without triggering real HTTP requests to PyPI or complex logic.
"""

from unittest.mock import patch
from dephunter.analysis.analysis_pipeline import run_analysis


# We use @patch to temporarily replace the real functions with fake ones (mocks)
# during the execution of this test. Note that the path must be exactly where
# the functions are imported INSIDE analysis_pipeline.py.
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
    functions, passes the cleaned data to the analyzers, and formats the final report.
    """
    # 1. ARRANGE: Set up the fake inputs (what the pipeline receives)
    mock_project_name = "DephunterTest"
    mock_declared_list = ["requests", "pandas", "flask"]
    mock_installed_dict = {"requests": "2.31.0", "pandas": "2.0.0", "flask": "3.0.0"}
    mock_used_raw = ["requests", "os", "sys"]
    mock_import_map = {"requests": ["main.py"], "os": ["utils.py"]}

    # 1.1 ARRANGE: Configure the fakes (mocks) to return specific values when called
    mock_analyze_native.return_value = ["requests"]  # 'os' and 'sys' removed
    mock_filter_import_map.return_value = {"requests": ["main.py"]}

    mock_analyze_zombies.return_value = ["pandas", "flask"]
    mock_analyze_ghosts.return_value = {}
    mock_analyze_outdated.return_value = [
        {"package": "requests", "current_version": "2.31.0", "latest_version": "2.32.0"}
    ]

    # 2. ACT: Run the pipeline
    result = run_analysis(
        project_name=mock_project_name,
        declared_dependencies_list=mock_declared_list,
        installed_versions_dict=mock_installed_dict,
        used_dependencies_raw=mock_used_raw,
        import_map=mock_import_map,
    )

    # 3. ASSERT: Verify if the pipeline did its job correctly

    # Check if the final dictionary has the exact expected keys and values
    assert isinstance(result, dict)
    assert "zombies" in result
    assert "ghosts" in result
    assert "outdated" in result

    assert result["zombies"] == ["pandas", "flask"]
    assert result["ghosts"] == {}
    assert len(result["outdated"]) == 1

    # Check if the pipeline called the data cleaning functions with the raw data
    mock_analyze_native.assert_called_once_with(mock_used_raw, mock_project_name)
    mock_filter_import_map.assert_called_once_with(mock_import_map, mock_project_name)

    # Check if the pipeline passed the *cleaned* data to the analyzers, not the raw data
    mock_analyze_zombies.assert_called_once_with(
        mock_declared_list, mock_analyze_native.return_value
    )
    mock_analyze_ghosts.assert_called_once_with(
        mock_declared_list, mock_filter_import_map.return_value
    )

    # Check if the outdated analyzer received the dictionary as expected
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

    # Simulating a normal execution for static analysis
    mock_analyze_native.return_value = ["requests"]
    mock_filter_import_map.return_value = {"requests": ["main.py"]}
    mock_analyze_zombies.return_value = []
    mock_analyze_ghosts.return_value = {}

    # THE TRICK: Force the PyPI mock to throw an error instead of returning data
    mock_analyze_outdated.side_effect = Exception("Connection Timeout with PyPI")

    # 2. ACT
    result = run_analysis(
        project_name="FaultToleranceTest",
        declared_dependencies_list=mock_declared_list,
        installed_versions_dict=mock_installed_dict,
        used_dependencies_raw=["requests"],
        import_map={"requests": ["main.py"]},
    )

    # 3. ASSERT
    # The pipeline MUST survive and return the results for zombies and ghosts
    assert result["zombies"] == []
    assert result["ghosts"] == {}

    # The outdated list MUST be empty because the try/except block handled the crash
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

    Ensures the pipeline can handle empty lists and dictionaries without crashing.
    """
    # 1. ARRANGE
    mock_analyze_native.return_value = []
    mock_filter_import_map.return_value = {}
    mock_analyze_zombies.return_value = []
    mock_analyze_ghosts.return_value = {}
    mock_analyze_outdated.return_value = []

    # 2. ACT (Passing empty data structures)
    result = run_analysis(
        project_name="EmptyProject",
        declared_dependencies_list=[],
        installed_versions_dict={},
        used_dependencies_raw=[],
        import_map={},
    )

    # 3. ASSERT
    assert result["zombies"] == []
    assert result["ghosts"] == {}
    assert result["outdated"] == []

    # Verifies if the analyzers were called with empty parameters
    mock_analyze_zombies.assert_called_once_with([], [])
    mock_analyze_outdated.assert_called_once_with({})