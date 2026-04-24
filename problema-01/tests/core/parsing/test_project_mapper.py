"""
Tests for the Project Mapper module.
"""

import pytest
from dephunter.parsing.project_mapper import map_local_modules


def test_map_local_modules_success():
    """Ensures local python files are correctly identified as local modules."""
    source_files = ["src/utils.py", "src/database.py", "main.py"]
    project_name = "my_app"
    declared_deps = ["requests"]

    local, shadowed = map_local_modules(source_files, project_name, declared_deps)

    assert "utils" in local
    assert "database" in local
    assert "main" in local
    assert len(shadowed) == 0


def test_map_local_modules_init_files():
    """Verifies that __init__.py files are mapped to their parent folder name."""
    source_files = ["dephunter/parsing/__init__.py"]
    project_name = "other_project"
    declared_deps = []

    local, _ = map_local_modules(source_files, project_name, declared_deps)

    assert "parsing" in local


def test_map_local_modules_protection_logic():
    """Ensures the project name itself is not added to local modules (Double Protection)."""
    project_name = "dephunter"
    source_files = ["dephunter/core.py"]
    declared_deps = []

    local, shadowed = map_local_modules(source_files, project_name, declared_deps)

    # Should not be in local because it matches project_name
    assert "core" in local
    assert "dephunter" not in local


def test_map_local_modules_shadowed_dependencies():
    """Verify that local files with the same name as dependencies are marked as shadowed."""
    source_files = ["src/requests.py", "src/pandas.py"]
    project_name = "analyzer"
    declared_deps = ["requests", "pandas"]

    local, shadowed = map_local_modules(source_files, project_name, declared_deps)

    assert len(local) == 0
    assert "requests" in shadowed
    assert "pandas" in shadowed


def test_map_local_modules_empty_input():
    """Handles empty source file lists gracefully."""
    local, shadowed = map_local_modules([], "any_project", [])

    assert isinstance(local, set)
    assert isinstance(shadowed, set)
    assert len(local) == 0
    assert len(shadowed) == 0


def test_map_local_modules_supports_namespace_packages():
    """
    Ensures that folders without __init__.py (Namespace Packages)
    are also mapped as local modules to prevent False Ghosts.
    """
    source_files = [
        "src/api/client.py",
    ]

    local_modules, shadowed = map_local_modules(
        source_files, project_name="my_project", declared_deps=[]
    )

    # Both the file 'client' and its parent folder 'api' must be local!
    assert "client" in local_modules
    assert "api" in local_modules
    assert not shadowed
