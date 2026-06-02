"""
Tests for the Import Parser module.
"""

import pytest
from dephunter.parsing.import_parser import extract_python_imports


def test_extract_python_imports_success(tmp_path):
    """Ensures standard and aliased imports are correctly extracted from a file."""
    directory = tmp_path / "sub"
    directory.mkdir()
    file_path = directory / "example_code.py"
    file_path.write_text("import pandas as pd\nimport requests\nfrom os import path")

    result = extract_python_imports(str(file_path))
    imports_found = result.get("imports", [])

    assert "pandas" in imports_found
    assert "requests" in imports_found
    assert "os" in imports_found


def test_extract_python_imports_empty_code(tmp_path):
    """Ensures the parser returns an empty list for files without imports."""
    file_path = tmp_path / "empty_code.py"
    file_path.write_text("print('Hello World')")

    result = extract_python_imports(str(file_path))

    assert isinstance(result, dict)
    assert len(result.get("imports", [])) == 0


def test_extract_python_imports_syntax_error(tmp_path):
    """Ensures the parser handles files with syntax errors gracefully."""
    file_path = tmp_path / "invalid_code.py"
    file_path.write_text("import pandas as (((((")

    result = extract_python_imports(str(file_path))

    assert "imports" in result
    assert len(result["imports"]) == 0


def test_extract_python_imports_file_not_found():
    """Ensures the parser handles a non-existent file path gracefully."""
    result = extract_python_imports("/nonexistent/path/fake_file.py")

    assert isinstance(result, dict)
    assert result.get("imports") == []


def test_extract_python_imports_return_structure(tmp_path):
    """Ensures the return value matches the expected contract."""
    file_path = tmp_path / "sample.py"
    file_path.write_text("import os")

    result = extract_python_imports(str(file_path))

    assert isinstance(result, dict)
    assert "file" in result
    assert "imports" in result
    assert result["file"] == str(file_path)
    assert isinstance(result["imports"], list)


def test_extract_python_imports_relative_import(tmp_path):
    """Ensures relative imports are handled without raising exceptions."""
    file_path = tmp_path / "module.py"
    file_path.write_text("from . import utils\nfrom ..models import User")

    result = extract_python_imports(str(file_path))

    assert isinstance(result, dict)
    assert "imports" in result
    assert isinstance(result["imports"], list)

def test_extract_python_imports_namespace(tmp_path):
    """Ensures namespace packages (with dots) are extracted without being truncated."""
    file_path = tmp_path / "namespace.py"
    file_path.write_text("import google.cloud.storage\nfrom azure.identity import DefaultAzureCredential")

    result = extract_python_imports(str(file_path))
    imports_found = result.get("imports", [])

    assert "google.cloud.storage" in imports_found
    assert "azure.identity" in imports_found
