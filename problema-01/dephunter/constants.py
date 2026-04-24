ALLOWED_EXTENSIONS = {".py", ".ipynb", ".lock", ".toml", ".txt"}

DEFAULT_PATHS_TO_IGNORE = ["tests", "docs", ".venv", "__pycache__"]

PACKAGE_ALIASES = {
    "sklearn": "scikit-learn",
    "cv2": "opencv-python",
    "google.cloud.storage": "google-cloud-storage",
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

DEMO_ZIP_PATH = "projeto_demo/projeto_fake_2.zip"
