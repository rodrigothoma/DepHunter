"""
Módulo de Leitura de Arquivos de Configuração de Dependências.

Responsável por varrer os arquivos de gerenciamento de pacotes
(requirements.txt, pyproject.toml, uv.lock) para extrair o nome do projeto,
a lista de dependências declaradas pelo desenvolvedor e as versões exatas fixadas.
"""

import re
import tomllib


def read_requirements(file_path: str) -> tuple[list[str], dict[str, str]]:
    """
    Lê um requirements.txt.
    Retorna uma tupla com:
    1. Lista de dependências declaradas (ex: ['requests', 'pandas'])
    2. Dicionário com versões exigidas (ex: {'pandas': '2.0.0', 'requests': '2.31.0'})
    """
    declared = []
    exact_versions = {}
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            for line in file:
                line = line.strip()
                if not line or line.startswith("#"):
                    continue

                # Divide a linha no primeiro sinal matemático que encontrar
                parts = re.split(r"[=<>~!]+", line, maxsplit=1)
                name = parts[0].strip()

                if name:
                    declared.append(name)

                    # Se a lista 'parts' tiver tamanho > 1, significa que havia uma versão declarada
                    if len(parts) > 1:
                        version = parts[1].split(";")[0].strip()
                        exact_versions[name] = version

    except Exception as e:
        print(f"Erro ao ler {file_path}: {e}")

    return declared, exact_versions


def read_pyproject(file_path: str) -> list[str]:
    """
    Lê um pyproject.toml.
    Extrai apenas os nomes das dependências declaradas no bloco [project.dependencies].
    """
    declared = []
    try:
        with open(file_path, "rb") as file:
            data = tomllib.load(file)

        deps = data.get("project", {}).get("dependencies", [])

        for dep in deps:
            name = re.split(r"[=<>~!]", dep)[0].strip()
            if name:
                declared.append(name)

    except Exception as e:
        print(f"Erro ao ler {file_path}: {e}")

    return declared


def read_uv_lock(file_path: str) -> dict[str, str]:
    """
    Lê um uv.lock.
    Extrai o nome do pacote e a versão EXATA instalada.
    """
    exact_versions = {}
    try:
        with open(file_path, "rb") as file:
            data = tomllib.load(file)

        packages = data.get("package", [])

        for package in packages:
            name = package.get("name")
            version = package.get("version")
            if name and version:
                exact_versions[name] = version

    except Exception as e:
        print(f"Erro ao ler {file_path}: {e}")

    return exact_versions


def get_project_name(file_path: str) -> str:
    """
    Lê o pyproject.toml e descobre qual é o nome do projeto que está sendo analisado.
    """
    try:
        with open(file_path, "rb") as file:
            data = tomllib.load(file)

        return data.get("project", {}).get("name", "")

    except Exception as e:
        print(f"Erro ao tentar ler o nome do projeto em {file_path}: {e}")
        return ""


# --- BLOCO DE TESTES ---
if __name__ == "__main__":
    print("--- Testando os Parsers de Configuração ---")

    test_toml_path = "pyproject.toml"
    test_lock_path = "uv.lock"

    print("\nLendo pyproject.toml (Dependências Declaradas):")
    toml_declared = read_pyproject(test_toml_path)
    print(toml_declared)

    print("\nLendo uv.lock (Versões Exatas Instaladas):")
    lock_versions = read_uv_lock(test_lock_path)
    project_name = get_project_name("problema-01/pyproject.toml")
    print(f"\nNome do Projeto Analisado: {project_name}")
