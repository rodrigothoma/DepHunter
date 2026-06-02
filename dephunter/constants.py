ALLOWED_EXTENSIONS = {".py", ".ipynb", ".lock", ".toml", ".txt"}

DEFAULT_PATHS_TO_IGNORE = ["tests", "docs", "examples", ".venv", "__pycache__"]

# Maps import names (as they appear in source code, lowercased, dots replaced with underscores)
# to their canonical PyPI distribution names.
# Direction: "import name" -> "PyPI package name"
PACKAGE_ALIASES = {
    "sklearn": "scikit-learn",
    "cv2": "opencv-python",
    "google_cloud_storage": "google-cloud-storage",
    "pil": "Pillow",
    "yaml": "PyYAML",
    "bs4": "beautifulsoup4",
    "dotenv": "python-dotenv",
}

# Dispatch Table: Maps file names or suffixes directly to their target categories.
CATEGORY_MAP = {
    "requirements.txt": "requirements",
    "pyproject.toml": "pyproject",
    "uv.lock": "lockfile",
    "poetry.lock": "lockfile",
    ".py": "source_code",
    ".ipynb": "notebooks",
}

DEMO_ZIP_PATH = "projeto_demo/projeto_fake_2.zip"
