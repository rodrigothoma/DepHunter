"""
Tests for the Dependency Configuration Files Reading Module.

Uses pytest's tmp_path fixture to dynamically create temporary
config files (requirements.txt, toml, etc.) during test execution.
"""

from dephunter.parsing.dep_parser import (
    read_requirements,
    read_pyproject,
    read_uv_lock,
    read_poetry_lock,
    get_project_name,
    process_all_dependencies,
)


def test_read_requirements(tmp_path):
    """Ensures requirements.txt is read correctly, handling comments and versions."""
    # 1. ARRANGE: Create a temporary file simulating requirements.txt
    req_file = tmp_path / "requirements.txt"
    req_file.write_text(
        "# This is a comment\n"
        "requests==2.31.0\n"
        "pandas>=2.0.0; python_version < '3.12'\n"
        "flask\n"
        "numpy~=1.26.0\n"
    )

    # 2. ACT
    declared, versions = read_requirements(str(req_file))

    # 3. ASSERT
    assert "requests" in declared
    assert "flask" in declared
    assert "pandas" in declared

    # Check if exact versions were parsed correctly (ignoring environment markers)
    assert versions.get("requests") == "2.31.0"
    assert versions.get("pandas") == "2.0.0"
    assert versions.get("numpy") == "1.26.0"
    assert "flask" not in versions  # Flask was declared without a version


def test_read_pyproject(tmp_path):
    """Ensures pyproject.toml dependencies are extracted correctly."""
    toml_file = tmp_path / "pyproject.toml"
    toml_file.write_text(
        "[project]\n"
        "name = 'my_cool_project'\n"
        "dependencies = [\n"
        "    'requests>=2.25.1',\n"
        "    'fastapi',\n"
        "]\n"
    )

    declared = read_pyproject(str(toml_file))

    assert "requests" in declared
    assert "fastapi" in declared
    assert len(declared) == 2


def test_get_project_name(tmp_path):
    """Ensures the project name is fetched from pyproject.toml."""
    toml_file = tmp_path / "pyproject.toml"
    toml_file.write_text(
        "[project]\n" "name = 'dephunter-core'\n" "version = '1.0.0'\n"
    )

    name = get_project_name(str(toml_file))
    assert name == "dephunter-core"


def test_read_lockfiles(tmp_path):
    """Ensures uv.lock and poetry.lock formats are parsed correctly."""
    lock_file = tmp_path / "uv.lock"
    lock_file.write_text(
        "[[package]]\n"
        "name = 'httpx'\n"
        "version = '0.27.0'\n\n"
        "[[package]]\n"
        "name = 'pydantic'\n"
        "version = '2.6.3'\n"
    )

    versions = read_uv_lock(str(lock_file))
    # poetry_lock uses the exact same structure in TOML
    poetry_versions = read_poetry_lock(str(lock_file))

    assert versions["httpx"] == "0.27.0"
    assert versions["pydantic"] == "2.6.3"
    assert poetry_versions == versions


def test_process_all_dependencies_facade(tmp_path):
    """Ensures the facade correctly aggregates data from multiple files."""
    # 1. ARRANGE: Create multiple config files in the temporary directory
    req_file = tmp_path / "requirements.txt"
    req_file.write_text("requests\n")

    toml_file = tmp_path / "pyproject.toml"
    toml_file.write_text("[project]\nname = 'test-facade'\ndependencies = ['flask']\n")

    lock_file = tmp_path / "uv.lock"
    lock_file.write_text("[[package]]\nname = 'requests'\nversion = '2.31.0'\n")

    important_files = {
        "requirements": [str(req_file)],
        "pyproject": [str(toml_file)],
        "lockfile": [str(lock_file)],
    }

    # 2. ACT
    declared, installed, name = process_all_dependencies(important_files)

    # 3. ASSERT
    assert name == "test-facade"
    assert "requests" in declared
    assert "flask" in declared
    assert installed.get("requests") == "2.31.0"
