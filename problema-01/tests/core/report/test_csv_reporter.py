"""
Tests for the CSV Reporter module.
"""


from dephunter.report.csv_reporter import build_csv_report, generate_csv_report

def test_build_csv_report_content(sample_analysis_results):
    """
    Ensures the CSV string is correctly formatted with headers and mapped values.
    """
    csv_output = build_csv_report(sample_analysis_results)
    
    assert "sep=;\n" in csv_output
    assert "Category;Package;Details" in csv_output
    
    assert "Zombie;flask;Not used in code" in csv_output
    assert "Zombie;black;Not used in code" in csv_output
    
    assert "Ghost;requests;Found in: src/api.py|src/main.py" in csv_output
    
    assert "Outdated;numpy;1.20.0 -> 1.26.4" in csv_output
    assert "Outdated;internal-lib;Not found on PyPI" in csv_output
    assert "Outdated;requests;PyPI connection error" in csv_output


def test_generate_csv_report_file_creation(sample_analysis_results, tmp_path):
    """
    Ensures the CSV file is physically created and its content is valid.
    """
    report_file = tmp_path / "reports" / "full_analysis.csv"
    
    generate_csv_report(sample_analysis_results, str(report_file))
    
    assert report_file.exists()
    content = report_file.read_text(encoding="utf-8")

    assert "sep=;" in content
    assert "Category;Package;Details" in content
    assert "Ghost;pandas;Found in: src/data_processing.py" in content