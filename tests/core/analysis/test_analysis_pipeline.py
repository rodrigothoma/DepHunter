"""
Test module for the Analysis Pipeline.

Adapted to handle the new metadata enrichment flow (US06) where
get_pypi_info is called during Zombie and Ghost analysis.
"""

from unittest.mock import patch
from dephunter.analysis.analysis_pipeline import run_analysis


@patch("dephunter.analysis.analysis_pipeline.get_pypi_info")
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
    mock_get_pypi_info,
) -> None:
    """
    Ensures that the pipeline correctly receives the raw data, cleans it,
    calls the analyzers, and enriches Zombies and Ghosts with PyPI metadata.
    """
    mock_project_name = "DephunterTest"
    mock_declared_list = ["requests", "pandas", "flask"]
    mock_installed_dict = {"requests": "2.31.0"}
    mock_used_raw = ["requests", "os"]
    mock_import_map = {"requests": ["main.py"], "os": ["utils.py"]}

    mock_analyze_native.return_value = ["requests"]
    mock_filter_import_map.return_value = {"requests": ["main.py"]}

    mock_analyze_zombies.return_value = ["pandas"]
    mock_analyze_ghosts.return_value = {"flask": ["api.py"]}
    mock_analyze_outdated.return_value = [{"package": "requests", "status": "outdated"}]

    # Mocking the new tuple return format from PyPI (version, date, size)
    mock_get_pypi_info.return_value = ("2.0.0", "2024-01-01T10:00:00", 50000)

    result = run_analysis(
        project_name=mock_project_name,
        declared_dependencies_list=mock_declared_list,
        installed_versions_dict=mock_installed_dict,
        used_dependencies_raw=mock_used_raw,
        import_map=mock_import_map,
        dynamic_local_modules=set(),
    )

    assert isinstance(result, dict)

    # Validating enriched structure for Zombies
    assert len(result["zombies"]) == 1
    assert result["zombies"][0]["package"] == "pandas"
    assert result["zombies"][0]["size_bytes"] == 50000

    # Validating enriched structure for Ghosts
    assert len(result["ghosts"]) == 1
    assert result["ghosts"][0]["package"] == "flask"
    assert result["ghosts"][0]["size_bytes"] == 50000

    assert len(result["outdated"]) == 1


@patch("dephunter.analysis.analysis_pipeline.get_pypi_info")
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
    mock_get_pypi_info,
) -> None:
    """
    Test the Fault Tolerance of the pipeline if PyPI throws an exception.
    """
    mock_analyze_native.return_value = ["requests"]
    mock_filter_import_map.return_value = {"requests": ["main.py"]}
    mock_analyze_zombies.return_value = []
    mock_analyze_ghosts.return_value = {}

    # Forcing Outdated analyzer to fail
    mock_analyze_outdated.side_effect = Exception("Connection Timeout with PyPI")

    result = run_analysis(
        project_name="FaultToleranceTest",
        declared_dependencies_list=["requests"],
        installed_versions_dict={"requests": "2.31.0"},
        used_dependencies_raw=["requests"],
        import_map={"requests": ["main.py"]},
        dynamic_local_modules=set(),
    )

    assert result["zombies"] == []
    assert result["ghosts"] == []
    assert result["outdated"] == []
