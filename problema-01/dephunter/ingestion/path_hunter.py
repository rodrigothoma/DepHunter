"""Um codigo que percorre os diretorios e subdiretorios procurando por arquivos .py e .ipynb, além do requirements.txt e do pyproject.toml
e retorna uma lista de caminhos desses arquivos para serem usados no filter :)."""

import os


TARGET_EXTENSIONS = {".py", ".ipynb"}
TARGET_FILES = {"requirements.txt", "pyproject.toml"}


def is_relevant_file(filename: str) -> bool:
    """
    Verifica se um arquivo é relevante para a análise.

    Args:
        filename: nome do arquivo a ser verificado.

    Returns:
        bool: True se o arquivo for relevante, False caso contrário.
    """

    if os.path.splitext(filename)[1] in TARGET_EXTENSIONS:
        return True

    if filename in TARGET_FILES:
        return True

    return False


def list_files(directory: str) -> list[str]:
    """
    Lista todos os arquivos relevantes em um diretório e seus subdiretórios.

    Args:
        directory: caminho do diretório a ser percorrido.

    Returns:
        list[str]: lista de caminhos dos arquivos relevantes.
    """
    found_files = []

    for tuple in os.walk(directory):
        current_directory = tuple[0]
        subdirectories = tuple[1]
        files = tuple[2]
        for file in files:
            complete_file_path = os.path.join(current_directory, file)
            if is_relevant_file(file):
                found_files.append(complete_file_path)

    return found_files


def hunt_paths(directory: str) -> list[str]:
    """
    Verifica se o diretório existe e orquestra a busca de arquivos relevantes em um diretório e retorna somente os caminhos que são relevantes para a análise.

    Args:
        directory: caminho do diretório raiz a ser analisado.

    Returns:
        list[str]: Lista com os caminhos completos dos arquivos relevantes encontrados.
    """
    if not os.path.exists(directory):
        raise FileNotFoundError("Diretório não encontrado: " + directory)
    result = list_files(directory)
    return result


if __name__ == "__main__":
    # Teste 1 — is_relevant_file()
    print("=== Teste is_relevant_file ===")
    print(f"teste1.py → {'Sim' if is_relevant_file('teste1.py') else 'Não'}")
    print(f"teste2.ipynb → {'Sim' if is_relevant_file('teste2.ipynb') else 'Não'}")
    print(f"pyproject.toml → {'Sim' if is_relevant_file('pyproject.toml') else 'Não'}")
    print(f"README.md → {'Sim' if is_relevant_file('README.md') else 'Não'}")

    # Teste 2 — hunt_paths()
    print("\n=== Teste hunt_paths ===")
    caminho_teste = os.path.join(os.path.dirname(__file__), "test_directory")
    try:
        resultado = hunt_paths(caminho_teste)
        print("\nArquivos encontrados:")
        for path in resultado:
            print(f"- {path}")
    except Exception as e:
        print(e)
