"""
Tests for the Native and Project Imports Filtering Module.
"""

import sys
from dephunter.analysis.native_analyzer import analyze_native, filter_import_map


def test_analyze_native_removes_stdlib():
    """Ensures Python standard libraries are removed."""
    raw_imports = ["os", "json", "requests", "math", "pandas"]
    clean = analyze_native(raw_imports, "dephunter")

    assert "os" not in clean
    assert "json" not in clean
    assert "math" not in clean
    assert "requests" in clean
    assert "pandas" in clean
    assert len(clean) == 2


def test_analyze_native_removes_project_name():
    """Ensures the project's own name is ignored."""
    raw_imports = ["dephunter", "flask"]
    clean = analyze_native(raw_imports, "dephunter")

    assert "dephunter" not in clean
    assert "flask" in clean
    assert len(clean) == 1


def test_filter_import_map_cleans_dictionary():
    """Ensures cleaning also works on the mapping dictionary."""
    import_map = {
        "os": ["src/main.py"],
        "dephunter": ["src/api.py"],
        "django": ["src/app.py", "src/models.py"],
    }

    clean_map = filter_import_map(import_map, "dephunter")

    assert "os" not in clean_map
    assert "dephunter" not in clean_map
    assert "django" in clean_map
    assert len(clean_map["django"]) == 2

<<<<<<< HEAD:problema-01/tests/core/test_native_analyzer.py

def test_analyze_native_ignores_common_local_modules():
    """Ensures the MVP heuristic ignores common local file names."""
    raw_imports = ["requests", "helpers", "utils", "pandas", "config"]

    clean = analyze_native(raw_imports, "meu_projeto_fake")

    assert "helpers" not in clean
    assert "utils" not in clean
    assert "config" not in clean

    assert "requests" in clean
    assert "pandas" in clean
=======
def test_analyze_native_with_mixed_casing():

    raw_imports = ["OS", "Sys", "Requests"]
    clean = analyze_native(raw_imports, "dephunter")
    assert "os" not in [c.lower() for c in clean]
    assert "sys" not in [c.lower() for c in clean]
    assert "requests" in [c.lower() for c in clean]
>>>>>>> 91f64bc7b67d9f54c1f34c1dba17fcbde44b5c7b:problema-01/tests/core/analysis/test_native_analyzer.py
