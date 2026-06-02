"""
Tests for the Native and Project Imports Filtering Module.

Covers: stdlib filtering, project self-import filtering, dynamic local module
filtering, underscore-prefixed private/stub import filtering, and import map cleaning.
"""

import pytest
from dephunter.analysis.native_analyzer import analyze_native, filter_import_map


# ---------------------------------------------------------------------------
# analyze_native
# ---------------------------------------------------------------------------


def test_filters_stdlib_imports():
    """Standard library modules must be removed from the clean list."""
    raw = ["os", "sys", "json", "requests"]
    result = analyze_native(raw, "myproject", set())
    assert "os" not in result
    assert "sys" not in result
    assert "json" not in result
    assert "requests" in result


def test_filters_project_self_import():
    """The project's own name must not appear in its own dependency list."""
    raw = ["myproject", "requests"]
    result = analyze_native(raw, "myproject", set())
    assert "myproject" not in result
    assert "requests" in result


def test_filters_dynamic_local_modules():
    """Modules identified as local at runtime must be excluded."""
    raw = ["utils", "helpers", "requests"]
    local_modules = {"utils", "helpers"}
    result = analyze_native(raw, "myproject", local_modules)
    assert "utils" not in result
    assert "helpers" not in result
    assert "requests" in result


def test_filters_underscore_prefixed_imports():
    """
    Private and type-stub modules starting with '_' must be excluded.
    '_typeshed' is the canonical real-world case (found in Flask source).
    """
    raw = ["_typeshed", "_thread", "_io", "requests"]
    result = analyze_native(raw, "myproject", set())
    assert "_typeshed" not in result
    assert "_thread" not in result
    assert "_io" not in result
    assert "requests" in result


def test_returns_sorted_deduplicated_list():
    """Output must be sorted and contain no duplicates."""
    raw = ["requests", "flask", "requests", "flask", "click"]
    result = analyze_native(raw, "myproject", set())
    assert result == sorted(set(result))
    assert len(result) == len(set(result))


def test_empty_raw_imports_returns_empty():
    """An empty import list must produce an empty result."""
    result = analyze_native([], "myproject", set())
    assert result == []


def test_all_imports_filtered_returns_empty():
    """When every import is native or local, the result must be empty."""
    raw = ["os", "sys", "_typeshed"]
    result = analyze_native(raw, "myproject", set())
    assert result == []


# ---------------------------------------------------------------------------
# filter_import_map
# ---------------------------------------------------------------------------


def test_filter_import_map_removes_stdlib():
    """Stdlib keys must be removed from the import map."""
    import_map = {
        "os": ["src/main.py"],
        "requests": ["src/api.py"],
    }
    result = filter_import_map(import_map, "myproject", set())
    assert "os" not in result
    assert "requests" in result


def test_filter_import_map_removes_project_name():
    """The project's own name must be removed from the import map."""
    import_map = {
        "myproject": ["src/utils.py"],
        "flask": ["src/app.py"],
    }
    result = filter_import_map(import_map, "myproject", set())
    assert "myproject" not in result
    assert "flask" in result


def test_filter_import_map_removes_local_modules():
    """Local module keys must be removed from the import map."""
    import_map = {
        "helpers": ["src/main.py"],
        "requests": ["src/api.py"],
    }
    result = filter_import_map(import_map, "myproject", {"helpers"})
    assert "helpers" not in result
    assert "requests" in result


def test_filter_import_map_removes_underscore_prefixed():
    """
    Keys starting with '_' must be removed from the import map.
    Covers the _typeshed false-positive case found during Flask analysis.
    """
    import_map = {
        "_typeshed": ["src/flask/app.py", "src/flask/typing.py"],
        "_thread": ["src/internal.py"],
        "requests": ["src/api.py"],
    }
    result = filter_import_map(import_map, "myproject", set())
    assert "_typeshed" not in result
    assert "_thread" not in result
    assert "requests" in result


def test_filter_import_map_preserves_file_lists():
    """File path lists must be preserved exactly for passing keys."""
    import_map = {
        "requests": ["src/api.py", "src/client.py"],
    }
    result = filter_import_map(import_map, "myproject", set())
    assert result["requests"] == ["src/api.py", "src/client.py"]


def test_filter_import_map_empty_returns_empty():
    """An empty import map must produce an empty result."""
    result = filter_import_map({}, "myproject", set())
    assert result == {}


# ---------------------------------------------------------------------------
# Normalization of dynamic_local_modules (bug fix)
# ---------------------------------------------------------------------------


def test_filters_local_module_with_uppercase():
    """
    Local modules with uppercase names must still be filtered correctly.
    Before the fix, 'MyModule' in dynamic_local_modules was compared raw
    against norm_imp (already lowercased), causing false ghost positives.
    """
    raw = ["MyModule", "requests"]
    local_modules = {"MyModule"}
    result = analyze_native(raw, "myproject", local_modules)
    assert "MyModule" not in result
    assert "requests" in result


def test_filters_local_module_with_hyphen():
    """
    Local modules with hyphens must be normalized before comparison.
    'My-Module' normalizes to 'my_module', so it must match correctly.
    """
    raw = ["My-Module", "flask"]
    local_modules = {"My-Module"}
    result = analyze_native(raw, "myproject", local_modules)
    assert "My-Module" not in result
    assert "flask" in result


def test_filter_import_map_normalizes_local_modules():
    """
    filter_import_map must normalize dynamic_local_modules before comparing,
    so uppercase or hyphenated local module names don't leak as ghost entries.
    """
    import_map = {
        "MyUtils": ["src/main.py"],
        "requests": ["src/api.py"],
    }
    result = filter_import_map(import_map, "myproject", {"MyUtils"})
    assert "MyUtils" not in result
    assert "requests" in result
