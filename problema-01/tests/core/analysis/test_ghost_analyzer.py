"""
Tests for the Ghost Dependencies Analyzer.
"""

from dephunter.analysis.ghost_analyzer import analyze_ghosts

def test_analyze_ghosts_clean_project():
    """
    Ensures that if all imported packages are declared,
    the function returns an empty dictionary (no ghosts).
    """

    declared = ["requests", "pandas", "numpy"]
    import_map = {
        "requests": ["src/api.py"],
        "pandas": ["src/data.py", "src/models.py"],
        "numpy": ["src/models.py"]
    }

    ghosts = analyze_ghosts(declared, import_map)

    assert ghosts == {}


def test_analyze_ghosts_finds_real_ghosts():
    """
    Ensures that packages used in the code but missing 
    from the declared list are caught.
    """

    declared = ["requests"]
    import_map = {
        "requests": ["src/main.py"],
        "boto3": ["src/aws.py"],        
        "fastapi": ["src/server.py"]    
    }

    ghosts = analyze_ghosts(declared, import_map)

    assert len(ghosts) == 2
    assert "boto3" in ghosts
    assert "fastapi" in ghosts
    assert ghosts["boto3"] == ["src/aws.py"]
    assert ghosts["fastapi"] == ["src/server.py"]


def test_analyze_ghosts_respects_normalization():
    """
    Ensures false positives don't happen due to 
    case sensitivity or dashes vs underscores.
    """
    declared = ["Flask-RESTful", "PyYAML"]
    
    import_map = {
        "flask_restful": ["src/api.py"],
        "yaml": ["src/config.py"]  
    }

    ghosts = analyze_ghosts(declared, import_map)

    assert ghosts == {}


def test_analyze_ghosts_sorts_and_deduplicates_files():
    """
    Ensures that if a ghost is found in multiple files,
    the resulting list of files has no duplicates and is alphabetical.
    """

    declared = []

    import_map = {
        "requests": ["src/z_last.py", "src/a_first.py", "src/z_last.py", "src/m_middle.py"]
    }

    ghosts = analyze_ghosts(declared, import_map)

    assert "requests" in ghosts
    
    expected_sorted_files = ["src/a_first.py", "src/m_middle.py", "src/z_last.py"]
    
    assert ghosts["requests"] == expected_sorted_files