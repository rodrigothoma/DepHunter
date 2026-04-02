"""
Módulo de Extração de Imports via AST.

Responsável por analisar estaticamente (sem executar) os arquivos de
código-fonte (.py e .ipynb) e mapear todas as bibliotecas importadas
utilizando a Árvore de Sintaxe Abstrata (Abstract Syntax Tree - AST) do Python.
"""

import ast
import json


def extract_python_imports(file_path: str) -> dict:
    """Extrai imports usando AST diretamente de arquivos .py."""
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
        print(f"Erro ao ler {file_path}: {e}")

    return {"arquivo": file_path, "imports": list(imports_set)}


def extract_notebook_imports(file_path: str) -> dict:
    """Abre o JSON do .ipynb, junta o código das células e extrai os imports."""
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
        print(f"Erro ao ler {file_path}: {e}")

    return {"arquivo": file_path, "imports": list(imports_set)}
