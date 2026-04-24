"""
Test module for the Dependency Configuration Files Reading Module.

Covers the main parsing scenarios for requirements.txt, pyproject.toml,
lockfiles, and the process_all_dependencies facade.
"""

from pathlib import Path


from dephunter.parsing.dep_parser import (
    get_project_name,
    process_all_dependencies,
    read_pyproject,
    read_requirements,
    read_uv_lock,
)


def test_read_requirements_with_versions(tmp_path: Path) -> None:
    """
    Verifies that read_requirements correctly extracts package names
    and their pinned versions from a requirements.txt file.
    """
    requirements = tmp_path / "requirements.txt"
    requirements.write_text(
        "requests==2.31.0\n" "pandas>=2.0.0\n" "# this is a comment\n" "flask\n"
    )

    declared, versions = read_requirements(str(requirements))

    assert "requests" in declared
    assert "pandas" in declared
    assert "flask" in declared
    assert versions["requests"] == "2.31.0"
    assert versions["pandas"] == "2.0.0"
    assert "flask" not in versions


def test_read_pyproject_extracts_dependencies(tmp_path: Path) -> None:
    """
    Verifies that read_pyproject correctly extracts dependency names
    from the [project.dependencies] block of a pyproject.toml file.
    """
    pyproject = tmp_path / "pyproject.toml"
    pyproject.write_bytes(
        b"[project]\n"
        b'name = "my-project"\n'
        b"dependencies = [\n"
        b'  "requests>=2.0",\n'
        b'  "pandas==2.1.0",\n'
        b'  "flask",\n'
        b"]\n"
    )

    declared = read_pyproject(str(pyproject))

    assert "requests" in declared
    assert "pandas" in declared
    assert "flask" in declared


def test_get_project_name(tmp_path: Path) -> None:
    """
    Verifies that get_project_name correctly reads the project name
    from a pyproject.toml file.
    """
    pyproject = tmp_path / "pyproject.toml"
    pyproject.write_bytes(b"[project]\n" b'name = "awesome-project"\n')

    name = get_project_name(str(pyproject))

    assert name == "awesome-project"


def test_process_all_dependencies_facade(tmp_path: Path) -> None:
    """
    Verifies that process_all_dependencies correctly aggregates results
    from multiple file types into a single unified output.
    """
    pyproject = tmp_path / "pyproject.toml"
    pyproject.write_bytes(
        b"[project]\n"
        b'name = "test-project"\n'
        b"dependencies = [\n"
        b'  "requests",\n'
        b"]\n"
    )

    requirements = tmp_path / "requirements.txt"
    requirements.write_text("pandas==2.0.0\n")

    important_files = {
        "pyproject": [str(pyproject)],
        "requirements": [str(requirements)],
        "lockfile": [],
    }

    declared, versions, project_name = process_all_dependencies(important_files)

    assert "requests" in declared
    assert "pandas" in declared
    assert versions["pandas"] == "2.0.0"
    assert project_name == "test-project"


def test_read_requirements_ignores_empty_lines(tmp_path: Path) -> None:
    """
    Verifies that read_requirements skips blank lines and comments
    without raising errors.
    """
    requirements = tmp_path / "requirements.txt"
    requirements.write_text("\n" "# only comments and blank lines\n" "\n")

    declared, versions = read_requirements(str(requirements))

    assert declared == []
    assert versions == {}


def test_read_uv_lock_extracts_versions(tmp_path: Path) -> None:
    """
    Verifies that read_uv_lock correctly extracts package names
    and their exact versions from a uv.lock file.
    """
    uv_lock = tmp_path / "uv.lock"
    uv_lock.write_bytes(
        b"[[package]]\n"
        b'name = "requests"\n'
        b'version = "2.31.0"\n'
        b"\n"
        b"[[package]]\n"
        b'name = "pandas"\n'
        b'version = "2.1.0"\n'
    )

    versions = read_uv_lock(str(uv_lock))

    assert versions["requests"] == "2.31.0"
    assert versions["pandas"] == "2.1.0"


def test_read_requirements_file_not_found() -> None:
    """
    Verifies that read_requirements handles a missing file gracefully
    without raising an exception.
    """
    declared, versions = read_requirements("non_existent_file.txt")

    assert declared == []
    assert versions == {}


def test_read_requirements_with_environment_markers(tmp_path: Path) -> None:
    """
    Verifies that read_requirements correctly strips environment markers
    from dependency lines (e.g. 'requests>=2.0; python_version >= "3.8"').
    """
    requirements = tmp_path / "requirements.txt"
    requirements.write_text('requests>=2.0; python_version >= "3.8"\n')

    declared, versions = read_requirements(str(requirements))

    assert "requests" in declared
    assert versions["requests"] == "2.0"
