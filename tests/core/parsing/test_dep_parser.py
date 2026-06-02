"""
Tests for the Dependency Configuration Files Reading Module.

Covers: requirements.txt parsing, PEP 621 pyproject.toml, Poetry pyproject.toml,
PEP 735 dependency-groups, combined pyproject formats, lockfile reading,
and the process_all_dependencies facade.
"""

import pytest
import tomllib
from pathlib import Path
from dephunter.parsing.dep_parser import (
    read_requirements,
    read_pyproject,
    read_uv_lock,
    read_poetry_lock,
    get_project_name,
    process_all_dependencies,
)


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------


def write_toml(tmp_path: Path, filename: str, content: str) -> str:
    """Writes a TOML file and returns its string path."""
    p = tmp_path / filename
    p.write_text(content, encoding="utf-8")
    return str(p)


def write_text(tmp_path: Path, filename: str, content: str) -> str:
    p = tmp_path / filename
    p.write_text(content, encoding="utf-8")
    return str(p)


# ---------------------------------------------------------------------------
# read_requirements
# ---------------------------------------------------------------------------


def test_read_requirements_basic(tmp_path):
    """Parses names and pinned versions from a standard requirements.txt."""
    path = write_text(
        tmp_path,
        "requirements.txt",
        """\
requests==2.31.0
flask>=2.0
# a comment
pandas==2.0.0
""",
    )
    declared, versions = read_requirements(path)
    assert "requests" in declared
    assert "flask" in declared
    assert "pandas" in declared
    assert versions["requests"] == "2.31.0"
    assert versions["pandas"] == "2.0.0"
    # flask has >= so version captured but no exact pin expected in dict
    assert "flask" in versions


def test_read_requirements_ignores_comments_and_blanks(tmp_path):
    """Empty lines and comments must be skipped."""
    path = write_text(
        tmp_path,
        "requirements.txt",
        """\
# just a comment

requests==2.31.0
""",
    )
    declared, _ = read_requirements(path)
    assert declared == ["requests"]


# ---------------------------------------------------------------------------
# read_pyproject — PEP 621
# ---------------------------------------------------------------------------


def test_read_pyproject_pep621(tmp_path):
    """Reads dependencies from [project.dependencies] (PEP 621 / uv / flit)."""
    path = write_toml(
        tmp_path,
        "pyproject.toml",
        """\
[project]
name = "myapp"
dependencies = [
    "requests>=2.0",
    "flask>=2.3",
    "celery[redis]>=5",
]
""",
    )
    result = read_pyproject(path)
    assert "requests" in result
    assert "flask" in result
    assert "celery" in result


def test_read_pyproject_pep621_optional_deps(tmp_path):
    """Reads [project.optional-dependencies] groups."""
    path = write_toml(
        tmp_path,
        "pyproject.toml",
        """\
[project]
name = "myapp"
dependencies = ["flask>=2.3"]

[project.optional-dependencies]
dotenv = ["python-dotenv"]
async = ["asgiref>=3.2"]
""",
    )
    result = read_pyproject(path)
    assert "flask" in result
    assert "python-dotenv" in result
    assert "asgiref" in result


# ---------------------------------------------------------------------------
# read_pyproject — Poetry
# ---------------------------------------------------------------------------


def test_read_pyproject_poetry(tmp_path):
    """Reads dependencies from [tool.poetry.dependencies], skipping 'python'."""
    path = write_toml(
        tmp_path,
        "pyproject.toml",
        """\
[tool.poetry]
name = "myapp"
version = "1.0.0"

[tool.poetry.dependencies]
python = "^3.10"
requests = "^2.31"
flask = "^2.3"
""",
    )
    result = read_pyproject(path)
    assert "requests" in result
    assert "flask" in result
    assert "python" not in result


def test_read_pyproject_poetry_groups(tmp_path):
    """Reads [tool.poetry.group.<name>.dependencies] dev groups."""
    path = write_toml(
        tmp_path,
        "pyproject.toml",
        """\
[tool.poetry.dependencies]
python = "^3.10"
flask = "^2.3"

[tool.poetry.group.dev.dependencies]
pytest = "^7.0"
mypy = "^1.0"
""",
    )
    result = read_pyproject(path)
    assert "flask" in result
    assert "pytest" in result
    assert "mypy" in result
    assert "python" not in result


# ---------------------------------------------------------------------------
# read_pyproject — PEP 735 dependency-groups
# ---------------------------------------------------------------------------


def test_read_pyproject_dependency_groups(tmp_path):
    """
    Reads [dependency-groups] (PEP 735 / uv format).
    This was the source of false ghost positives in the Flask analysis.
    """
    path = write_toml(
        tmp_path,
        "pyproject.toml",
        """\
[project]
name = "flask"
dependencies = ["click>=8.1", "werkzeug>=3.0"]

[dependency-groups]
dev = ["ruff", "tox", "tox-uv"]
tests = ["pytest", "python-dotenv"]
typing = ["mypy", "pyright", "typing_extensions"]
""",
    )
    result = read_pyproject(path, include_dev_groups=True)
    # Core deps
    assert "click" in result
    assert "werkzeug" in result
    # Dev group
    assert "ruff" in result
    assert "tox" in result
    # Tests group
    assert "pytest" in result
    assert "python-dotenv" in result
    # Typing group
    assert "mypy" in result
    assert "typing_extensions" in result


def test_read_pyproject_dependency_groups_skips_include_group(tmp_path):
    """
    dependency-groups can contain dicts like {include-group = "tests"}.
    These must be skipped without crashing.
    """
    path = write_toml(
        tmp_path,
        "pyproject.toml",
        """\
[project]
name = "myapp"
dependencies = []

[dependency-groups]
dev = ["ruff", {include-group = "tests"}]
tests = ["pytest"]
""",
    )
    result = read_pyproject(path, include_dev_groups=True)
    assert "ruff" in result
    assert "pytest" in result


def test_read_pyproject_deduplicates(tmp_path):
    """A package appearing in multiple groups must only appear once."""
    path = write_toml(
        tmp_path,
        "pyproject.toml",
        """\
[project]
dependencies = ["pytest"]

[dependency-groups]
tests = ["pytest"]
typing = ["pytest"]
""",
    )
    result = read_pyproject(path)
    assert result.count("pytest") == 1


# ---------------------------------------------------------------------------
# get_project_name
# ---------------------------------------------------------------------------


def test_get_project_name_pep621(tmp_path):
    """Reads project name from [project.name]."""
    path = write_toml(
        tmp_path,
        "pyproject.toml",
        """\
[project]
name = "myapp"
""",
    )
    assert get_project_name(path) == "myapp"


def test_get_project_name_poetry_fallback(tmp_path):
    """Falls back to [tool.poetry.name] when [project.name] is absent."""
    path = write_toml(
        tmp_path,
        "pyproject.toml",
        """\
[tool.poetry]
name = "myapp-poetry"
version = "1.0.0"
""",
    )
    assert get_project_name(path) == "myapp-poetry"


def test_get_project_name_returns_empty_on_missing(tmp_path):
    """Returns empty string when no name field is found."""
    path = write_toml(
        tmp_path,
        "pyproject.toml",
        """\
[build-system]
requires = ["flit_core"]
""",
    )
    assert get_project_name(path) == ""


# ---------------------------------------------------------------------------
# read_uv_lock / read_poetry_lock
# ---------------------------------------------------------------------------


def test_read_uv_lock(tmp_path):
    """Extracts name/version pairs from a uv.lock package list."""
    path = write_toml(
        tmp_path,
        "uv.lock",
        """\
[[package]]
name = "requests"
version = "2.31.0"

[[package]]
name = "flask"
version = "3.0.0"
""",
    )
    result = read_uv_lock(path)
    assert result["requests"] == "2.31.0"
    assert result["flask"] == "3.0.0"


def test_read_poetry_lock(tmp_path):
    """Extracts name/version pairs from a poetry.lock package list."""
    path = write_toml(
        tmp_path,
        "poetry.lock",
        """\
[[package]]
name = "click"
version = "8.1.3"

[[package]]
name = "werkzeug"
version = "3.0.1"
""",
    )
    result = read_poetry_lock(path)
    assert result["click"] == "8.1.3"
    assert result["werkzeug"] == "3.0.1"


# ---------------------------------------------------------------------------
# process_all_dependencies facade
# ---------------------------------------------------------------------------


def test_process_all_dependencies_combines_sources(tmp_path):
    """
    The facade must merge declared deps from pyproject and requirements,
    and installed versions from the lockfile.
    """
    pyproject = write_toml(
        tmp_path,
        "pyproject.toml",
        """\
[project]
name = "myapp"
dependencies = ["flask>=2.3"]

[dependency-groups]
dev = ["pytest"]
""",
    )
    requirements = write_text(tmp_path, "requirements.txt", "requests==2.31.0\n")
    lockfile = write_toml(
        tmp_path,
        "uv.lock",
        """\
[[package]]
name = "flask"
version = "3.0.0"

[[package]]
name = "requests"
version = "2.31.0"
""",
    )

    declared, versions, project_name = process_all_dependencies(
        {
            "pyproject": [pyproject],
            "requirements": [requirements],
            "lockfile": [lockfile],
        },
        include_dev_groups=True 
    )

    assert "flask" in declared
    assert "pytest" in declared
    assert "requests" in declared
    assert versions["flask"] == "3.0.0"
    assert versions["requests"] == "2.31.0"
    assert project_name == "myapp"


def test_process_all_dependencies_empty_input():
    """An empty file dict must return empty structures without crashing."""
    declared, versions, project_name = process_all_dependencies({})
    assert declared == set()
    assert versions == {}
    assert project_name == ""