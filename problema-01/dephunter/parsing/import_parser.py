import ast


def extract_imports(file_path: str) -> dict:
    """
    Lê um arquivo Python e usa a Árvore Sintática Abstrata (AST)
    para extrair apenas os imports reais, ignorando comentários e strings.
    """
    imports_set = set()

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            source_code = file.read()

        tree = ast.parse(source_code)

        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                for alias in node.names:
                    main_package = alias.name.split(".")[0]
                    imports_set.add(main_package)

            elif isinstance(node, ast.ImportFrom):
                if node.module:
                    main_package = node.module.split(".")[0]
                    imports_set.add(main_package)

    except SyntaxError:
        print(f"Aviso: Erro de sintaxe no arquivo {file_path}. Ele será ignorado.")
    except Exception as e:
        print(f"Erro ao ler {file_path}: {e}")

    return {"arquivo": file_path, "imports": list(imports_set)}


# BLOCO DE TESTE
if __name__ == "__main__":
    test_path = "teste_ast.py"
    with open(test_path, "w", encoding="utf-8") as f:
        f.write(
            "import os\nfrom datetime import datetime\n# import requests (isso deve ser ignorado!)\n"
        )

    print(extract_imports(test_path))
