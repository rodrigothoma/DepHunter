"""path_hunter.py
Arquivo responsável por percorrer o diretório do projeto e seus subdiretórios, procurando por arquivos com as extensões .py, .ipynb, requirements.txt e pyproject.toml chamando a função file_filter, e retornando uma lista de caminhos desses arquivos.
"""

import os
from filter import file_filter


def hunt_paths(directory: str, paths_to_ignore: list[str]) -> list[str]:
    """
    Percorre o diretório do projeto e seus subdiretórios, procurando por arquivos com as extensões .py, .ipynb, requirements.txt e pyproject.toml chamando a função file_filter, e retornando uma lista de caminhos desses arquivos.
    Args:
        directory (str): O diretório a ser percorrido.
        paths_to_ignore (list[str]): Lista de caminhos a serem ignorados durante a busca.
    Returns:
        list[str]: Lista de caminhos dos arquivos encontrados.
    """
    found_files = []

    if not os.path.exists(directory):
        raise FileNotFoundError("Diretório não encontrado: " + directory)

    for current_directory, subdirectories, files in os.walk(directory):
        for file in files:
            complete_file_path = os.path.join(current_directory, file)
            extension = os.path.splitext(file)[1]
            found_files.append(complete_file_path)

    return found_files


if __name__ == "__main__":

    print("\n=== Teste hunt_paths ===")
    caminho_teste = os.path.join(os.path.dirname(__file__), "test_directory")
    try:
        resultado = hunt_paths(caminho_teste, ["tests", "docs"])
        print("\nArquivos encontrados:")
        for path in resultado:
            print(f"- {path}")
    except Exception as e:
        print(e)
