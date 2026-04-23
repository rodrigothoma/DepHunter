"""
Tests for the File Filtering and Categorization Module.
"""

from dephunter.ingestion.filter import file_filter


def test_file_filter_ignores_directories():
    """Verifica se arquivos dentro de pastas ignoradas sao descartados ($O(1)$ set disjoint)."""
    paths = [
        "src/main.py",  # Unico que precisa passar
        "tests/test_main.py",
        "docs/index.md",
        ".venv/lib/requests.py",
    ]
    ignored = ["tests", "docs", ".venv"]

    result = file_filter(paths, ignored)

    assert "src/main.py" in result["source_code"]
    assert "tests/test_main.py" not in result["source_code"]
    assert ".venv/lib/requests.py" not in result["source_code"]
    assert "docs/index.md" not in result["source_code"]


def test_file_filter_categorizes_correctly():
    """Garante que o Dispatch Table roteia os arquivos para as chaves corretas."""
    paths = [
        "src/app.py",
        "requirements.txt",
        "pyproject.toml",
        "poetry.lock",
        "notebooks/data.ipynb",
    ]

    result = file_filter(paths, [])

    assert "src/app.py" in result["source_code"]
    assert "requirements.txt" in result["requirements"]
    assert "pyproject.toml" in result["pyproject"]
    assert "poetry.lock" in result["lockfile"]
    assert "notebooks/data.ipynb" in result["notebooks"]


def test_file_filter_ignores_invalid_extensions():
    """Garante que arquivos sem extensao permitida sao descartados."""
    paths = ["src/image.png", "readme.md", "src/main.py", "build/exec.exe"]

    result = file_filter(paths, [])

    assert "src/main.py" in result["source_code"]
    assert sum(len(files) for files in result.values()) == 1
