"""
Tests for the JSON Reporter module.
"""

import json
from dephunter.report.json_reporter import build_json_report, generate_json_report

def test_build_json_report_structure(sample_analysis_results):
    """
    Validates the JSON structure, including metadata and summary counts.
    Ensures it handles the enriched list-of-dicts structure for all categories.
    """
    json_str = build_json_report(sample_analysis_results)
    data = json.loads(json_str)
    
    assert "timestamp" in data
    
    assert data["summary"]["zombies_count"] == 2
    assert data["summary"]["ghosts_count"] == 2
    assert data["summary"]["outdated_count"] == 3
    
    assert data["details"]["ghosts"][0]["package"] == "requests"
    assert data["details"]["zombies"][0]["package"] == "flask"
    assert data["details"]["zombies"][0]["size_bytes"] == 10240


def test_generate_json_report_file_creation(sample_analysis_results, tmp_path):
    """
    Ensures the JSON file is correctly written to disk and is parsable.
    """
    report_file = tmp_path / "output" / "results.json"
    
    generate_json_report(sample_analysis_results, str(report_file))
    
    assert report_file.exists()
    
    with open(report_file, "r", encoding="utf-8") as f:
        loaded_data = json.load(f)
        
    assert loaded_data["summary"]["zombies_count"] == 2
    assert "timestamp" in loaded_data