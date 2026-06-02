"""
Tests for the Data Ingestion Orchestration Module.
"""

from unittest.mock import patch
from dephunter.ingestion.ingestion_pipeline import run_ingestion
from dephunter.constants import DEFAULT_PATHS_TO_IGNORE

@patch("dephunter.ingestion.ingestion_pipeline.file_filter")
@patch("dephunter.ingestion.ingestion_pipeline.hunt_paths")
@patch("dephunter.ingestion.ingestion_pipeline.extract_project")
def test_run_ingestion_default_paths(mock_extract, mock_hunt, mock_filter):
    """
    Ensures the pipeline orchestrates the 3 steps correctly
    using the default paths to ignore.
    """
    mock_extract.return_value = "/tmp/fake_dir"
    mock_hunt.return_value = ["/tmp/fake_dir/main.py", "/tmp/fake_dir/tests.py"]
    mock_filter.return_value = {"source_code": ["/tmp/fake_dir/main.py"]}

    final_result = run_ingestion("meu_projeto.zip")
    
    assert final_result == {"source_code": ["/tmp/fake_dir/main.py"]}

    mock_extract.assert_called_once_with("meu_projeto.zip")
    
    mock_hunt.assert_called_once_with("/tmp/fake_dir")
    
    mock_filter.assert_called_once_with(
        ["/tmp/fake_dir/main.py", "/tmp/fake_dir/tests.py"], 
        DEFAULT_PATHS_TO_IGNORE
    )


@patch("dephunter.ingestion.ingestion_pipeline.file_filter")
@patch("dephunter.ingestion.ingestion_pipeline.hunt_paths")
@patch("dephunter.ingestion.ingestion_pipeline.extract_project")
def test_run_ingestion_custom_paths(mock_extract, mock_hunt, mock_filter):
    """
    Ensures the pipeline respects the custom ignored paths
    provided by the user via GUI.
    """
    mock_extract.return_value = "/tmp/fake_dir"
    mock_hunt.return_value = ["/tmp/fake_dir/app.py"]
    mock_filter.return_value = {"source_code": ["/tmp/fake_dir/app.py"]}
    
    custom_ignores = ["minha_pasta_secreta", "outra_pasta"]

    run_ingestion("meu_projeto.zip", custom_paths_to_ignore=custom_ignores)

    mock_filter.assert_called_once_with(["/tmp/fake_dir/app.py"], custom_ignores)