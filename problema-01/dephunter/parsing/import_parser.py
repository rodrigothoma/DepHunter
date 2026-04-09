"""
AST Import Extraction Module.
Responsibly statically analyzes (without executing) source code files
(.py and .ipynb) and maps all imported libraries using the Python
Abstract Syntax Tree (AST).
"""
import ast
import json

def extract_python_imports(file_path: str) -> dict:
    """Extracts imports using AST directly from .py files."""
    imports_set = set()
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            source_code = file.read()
            
        tree = ast.parse(source_code)
        
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                for alias in node.names:
                    imports_set.add(alias.name.split(".")[0])
            elif isinstance(node, ast.ImportFrom):
                if node.module:
                    imports_set.add(node.module.split(".")[0])
                    
    except Exception as e:
        print(f"Error reading {file_path}: {e}")
        
    return {"file": file_path, "imports": list(imports_set)}

def extract_notebook_imports(file_path: str) -> dict:
    """Opens the .ipynb JSON, joins the cell code, and extracts imports."""
    imports_set = set()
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
                    imports_set.add(alias.name.split(".")[0])
            elif isinstance(node, ast.ImportFrom):
                if node.module:
                    imports_set.add(node.module.split(".")[0])
                    
    except Exception as e:
        print(f"Error reading {file_path}: {e}")
        
    return {"file": file_path, "imports": list(imports_set)}