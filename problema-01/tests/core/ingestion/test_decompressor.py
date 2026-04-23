"""
Tests for the initial data ingestion stage (Decompressor).
"""

import os
import zipfile
import pytest
from dephunter.ingestion.decompressor import extract_project

def test_extract_project_valid_zip(tmp_path):
    """
    Ensures that a valid .zip file is correctly extracted
    into a temporary directory.
    """
    dummy_zip_path = tmp_path / "test_project.zip"
    
    with zipfile.ZipFile(dummy_zip_path, 'w') as zip_ref:
        zip_ref.writestr("code.py", "print('hello world')")

    extracted_dir = extract_project(str(dummy_zip_path))

    assert os.path.exists(extracted_dir) 
    assert os.path.isdir(extracted_dir)  
    
    extracted_file_path = os.path.join(extracted_dir, "code.py")
    assert os.path.exists(extracted_file_path)


def test_extract_project_file_not_found():
    """
    Ensures that a FileNotFoundError is raised
    if the provided file path does not exist.
    """
    ghost_path = "ghost/path/project.zip"

    with pytest.raises(FileNotFoundError) as exc_info:
        extract_project(ghost_path)
    
    assert "Error: The file was not found" in str(exc_info.value)


def test_extract_project_invalid_zip(tmp_path):
    """
    Ensures that a ValueError is raised
    if the file exists but is not a valid .zip archive.
    """
    fake_zip_path = tmp_path / "fake_project.zip"
    fake_zip_path.write_text("I am just a text file, not a real zip!")

    with pytest.raises(ValueError) as exc_info:
        extract_project(str(fake_zip_path))
    
    assert "Error: The provided file is not a valid .zip archive" in str(exc_info.value)