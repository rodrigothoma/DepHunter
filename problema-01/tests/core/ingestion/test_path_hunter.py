"""
Tests for the Directory Traversal Module (Path Hunter).
"""

import os
import pytest
from dephunter.ingestion.path_hunter import hunt_paths

def test_hunt_paths_finds_all_files_in_subdirectories(tmp_path):
    """
    Ensures the hunter can recursively navigate through
    subdirectories and collect all file paths.
    """

    (tmp_path / "root_file.py").write_text("print('root')")
    
    sub_dir = tmp_path / "src"
    sub_dir.mkdir()
    (sub_dir / "app.py").write_text("print('app')")

    deep_dir = sub_dir / "utils"
    deep_dir.mkdir()
    (deep_dir / "helper.py").write_text("print('helper')")

    found_paths = hunt_paths(str(tmp_path))

    assert len(found_paths) == 3
    
    # We use 'any' to check if the file name exists in any of the returned absolute paths
    assert any("root_file.py" in path for path in found_paths)
    assert any("app.py" in path for path in found_paths)
    assert any("helper.py" in path for path in found_paths)


def test_hunt_paths_directory_not_found():
    """
    Ensures a FileNotFoundError is raised if the 
    provided directory does not exist.
    """
    ghost_directory = "/fake/path/that/does/not/exist"

    with pytest.raises(FileNotFoundError) as exc_info:
        hunt_paths(ghost_directory)
    
    assert "Directory not found" in str(exc_info.value)


def test_hunt_paths_empty_directory(tmp_path):
    """
    Ensures the function returns an empty list 
    when scanning a directory with no files (even if it has empty subfolders).
    """
    empty_sub = tmp_path / "empty_folder"
    empty_sub.mkdir()

    found_paths = hunt_paths(str(tmp_path))

    assert isinstance(found_paths, list)
    assert len(found_paths) == 0