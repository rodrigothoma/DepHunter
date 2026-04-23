ALLOWED_EXTENSIONS = {".py", ".ipynb", ".lock", ".toml", ".txt"}

DEFAULT_PATHS_TO_IGNORE = ["tests", "docs", ".venv", "__pycache__"]

PACKAGE_ALIASES = {
    "sklearn": "scikit-learn",
    "cv2": "opencv-python",
    "PIL": "Pillow",
    "yaml": "PyYAML",
    "bs4": "beautifulsoup4",
}

# Dispatch Table: Maps file names or suffixes directly to their target categories
CATEGORY_MAP = {
    "requirements.txt": "requirements",
    "pyproject.toml": "pyproject",
    "uv.lock": "lockfile",
    "poetry.lock": "lockfile",
    ".py": "source_code",
    ".ipynb": "notebooks",
}

COMMON_LOCAL_MODULES = {
    "helpers",
    "utils",
    "config",
    "models",
    "views",
    "controllers",
    "app",
    "main",
    "core",
    "tasks",
    "tests",
    "db",
    "database",
    "routes",
}

DEMO_ZIP_PATH = "projeto_demo/projeto_fake_2.zip"

DEFAULT_PATHS_TO_IGNORE = ["tests", "docs", ".venv", "__pycache__"]
