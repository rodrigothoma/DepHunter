"""
Módulo de Filtragem e Categorização de Arquivos.

Responsável por receber todos os caminhos extraídos do projeto, limpar
diretórios e extensões indesejadas (como lixos e pastas de teste), e
separar os arquivos úteis em suas respectivas categorias para o Parsing.
"""

from pathlib import Path
from dephunter.constants import ALLOWED_EXTENSIONS


def file_filter(
    all_paths: list[str], paths_to_ignore: list[str]
) -> dict[str, list[str]]:
    """
    Filtra os arquivos que serão levados para a etapa de parsing.

    Pega a lista de caminhos enviada pelo path_hunter e os categoriza em um
    dicionário. Ele ignora diretórios indesejados (como pastas de tests e docs)
    e garante que apenas arquivos com extensões ou nomes permitidos passem.

    Args:
        all_paths (list[str]): Lista completa com os caminhos dos arquivos a serem analisados.
        paths_to_ignore (list[str]): Lista de strings com os nomes das pastas que devem ser ignoradas.

    Returns:
        dict[str, list[str]]: Dicionário contendo os caminhos dos arquivos divididos
                              por categoria (source_code, requirements, pyproject, lockfile).
    """
    important_files = {
        "source_code": [],
        "requirements": [],
        "notebooks": [],
        "pyproject": [],
        "lockfile": [],
    }

    for path in all_paths:
        p = Path(path)
        ignore_path = False

        # Verifica se o termo a ser ignorado está presente no caminho atual
        for ignored in paths_to_ignore:
            if ignored in p.parts:
                ignore_path = True
                break

        # Verifica se o arquivo tem uma extensão permitida
        if p.suffix not in ALLOWED_EXTENSIONS:
            ignore_path = True

        if not ignore_path:
            file_name = p.name

            # Classifica o arquivo com base no nome ou extensão
            if file_name == "requirements.txt":
                important_files["requirements"].append(path)
            elif file_name == "pyproject.toml":
                important_files["pyproject"].append(path)
            elif file_name == "uv.lock":
                important_files["lockfile"].append(path)
            elif p.suffix in {".py"}:
                important_files["source_code"].append(path)
            elif p.suffix in {".ipynb"}:
                important_files["notebooks"].append(path)

    return important_files


# TESTE COM "MOCK" PARA O FILE FILTER, PARA TESTAR SE ELE REALMENTE IGNORA OS PATHS INUTEIS COMO POR EXEMPLO: TESTS E DOCS
if __name__ == "__main__":
    caminhos = [
        "projetodeteste/main.py",
        "projetodeteste/utils.py",
        "projetodeteste/seila.ipynb",
        "tests/test_main.py",
        "docs/usage.md",
        "requirements.txt",
        "fade.png",
        "uv.lock",
        ".venv/lib/python3.8/site-packages/__init__.py",
    ]
    diretoriosInuteis = ["tests", "docs", ".venv"]

    resultado = file_filter(caminhos, diretoriosInuteis)

    print("\n📦 Arquivos Categorizados e Filtrados:")
    for categoria, lista_arquivos in resultado.items():
        print(f"\n--- {categoria.upper()} ---")
        if not lista_arquivos:
            print("(Nenhum arquivo encontrado)")
        for path in lista_arquivos:
            print(f"{path}")
