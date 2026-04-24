"""
AST Import Extraction Module.

Responsibly statically analyzes (without executing) source code files
(.py and .ipynb) and maps all imported libraries using the Python
Abstract Syntax Tree (AST).
"""

import ast
import json


def extract_python_imports(file_path: str) -> dict:
    """
    Extracts all top-level imports from a .py file using the AST.

    Captures both 'import X' and 'from X import Y' statements,
    preserving the full module path (e.g., 'google.cloud.storage')
    to avoid false positives from namespace packages.

    Args:
        file_path: Absolute or relative path to the Python source file.

    Returns:
        A dictionary with keys 'file' (str) and 'imports' (list[str]).
    """
    imports_set: set[str] = set()
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            source_code = file.read()

        tree = ast.parse(source_code)

        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                for alias in node.names:
                    imports_set.add(alias.name)
            elif isinstance(node, ast.ImportFrom):
                if node.level == 0 and node.module:
                    imports_set.add(node.module)

    except Exception as e:
        print(f"Error reading {file_path}: {e}")

    return {"file": file_path, "imports": list(imports_set)}


def extract_notebook_imports(file_path: str) -> dict:
    """
    Extracts all top-level imports from a Jupyter Notebook (.ipynb) file.

    Opens the notebook JSON, concatenates all code cell sources, and
    parses the result with the AST. Preserves full module paths
    (e.g., 'google.cloud.storage') to avoid false positives.

    Args:
        file_path: Absolute or relative path to the .ipynb notebook file.

    Returns:
        A dictionary with keys 'file' (str) and 'imports' (list[str]).
    """
    imports_set: set[str] = set()
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            notebook = json.load(file)

        source_code = ""
        for cell in notebook.get("cells", []):
            if cell.get("cell_type") == "code":
                source = cell.get("source", [])
                if isinstance(source, list):
                    source_code += "".join(source) + "\n"
                else:
                    source_code += source + "\n"

        tree = ast.parse(source_code)

        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                for alias in node.names:
                    imports_set.add(alias.name)
            elif isinstance(node, ast.ImportFrom):
                if node.level == 0 and node.module:
                    imports_set.add(node.module)

    except Exception as e:
        print(f"Error reading {file_path}: {e}")

    return {"file": file_path, "imports": list(imports_set)}


def process_all_imports(important_files: dict[str, list[str]]) -> dict[str, set[str]]:
    """
    Facade that processes all source code and notebook imports in a single pass.

    Iterates over the categorized file lists and builds a full import map
    that associates each imported package name with the set of files that use it.

    Args:
        important_files: A dictionary with keys 'source_code' and 'notebooks',
                         each mapping to a list of file paths.

    Returns:
        A dictionary mapping each imported package name (str) to the set of
        file paths (set[str]) where it is imported.
    """
    import_map: dict[str, set[str]] = {}

    for path in important_files.get("source_code", []):
        result = extract_python_imports(path)
        if result and "imports" in result:
            for imp in result["imports"]:
                import_map.setdefault(imp, set()).add(result["file"])

    for path in important_files.get("notebooks", []):
        result = extract_notebook_imports(path)
        if result and "imports" in result:
            for imp in result["imports"]:
                import_map.setdefault(imp, set()).add(result["file"])

    return import_map
