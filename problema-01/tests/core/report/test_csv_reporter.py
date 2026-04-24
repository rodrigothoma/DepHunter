"""
Tests for the CSV Reporter module.

Fixtures use the enriched dict format for zombies and ghosts (with upload_date
and size_bytes) and the expanded column schema introduced in the latest version.
"""

import pytest
from dephunter.report.csv_reporter import build_csv_report, generate_csv_report


@pytest.fixture
def sample_analysis_results():
    return {
        "zombies": [
            {
                "package": "flask",
                "upload_date": "2024-01-01T00:00:00",
                "size_bytes": 10240,
            },
            {"package": "black", "upload_date": "N/A", "size_bytes": 0},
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


def test_build_csv_report_content(sample_analysis_results):
    """
    Ensures the CSV string is correctly formatted with the expanded headers
    and that each category maps to the right columns.
    """
    csv_output = build_csv_report(sample_analysis_results)

    # Separator hint for Excel
    assert "sep=;\n" in csv_output

    assert (
        "Category;Package;Current Version;Latest Version;Release Date;Size (Bytes);Notes/Files"
        in csv_output
    )

    # Zombies — no version info, descriptive note
    assert "Zombie;flask" in csv_output
    assert "Declared but not used in code" in csv_output
    assert "Zombie;black" in csv_output

    # Ghosts — files joined by pipe
    assert "Ghost;requests" in csv_output
    assert "Found in: src/api.py|src/main.py" in csv_output

    # Outdated — versions in separate columns now
    assert "Outdated;numpy;1.20.0;1.26.4" in csv_output
    assert (
        "Not found on PyPI" in csv_output or "Package not found on PyPI" in csv_output
    )
    assert "PyPI connection error" in csv_output


def test_generate_csv_report_file_creation(sample_analysis_results, tmp_path):
    """
    Ensures the CSV file is physically created at the given path
    and contains valid content.
    """
    report_file = tmp_path / "reports" / "full_analysis.csv"

    generate_csv_report(sample_analysis_results, str(report_file))

    assert report_file.exists()
    content = report_file.read_text(encoding="utf-8")

    assert "sep=;" in content
    assert (
        "Category;Package;Current Version;Latest Version;Release Date;Size (Bytes);Notes/Files"
        in content
    )
    assert "Ghost;pandas" in content
    assert "Found in: src/data_processing.py" in content
