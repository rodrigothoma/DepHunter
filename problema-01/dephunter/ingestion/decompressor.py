"""
Módulo responsável pela etapa inicial de ingestão de dados.

Contém a função que descomprime o projeto a ser analisado. Ele cria uma
pasta temporária para armazenar os arquivos descomprimidos e retorna o
caminho dessa pasta para ser utilizado posteriormente no módulo `path_hunter`,
que buscará os arquivos úteis.
"""

import zipfile
import tempfile
import os


def extract_project(zip_file_path: str) -> str:
    """
    Recebe o caminho de um arquivo .zip, cria uma pasta temporária,
    extrai o conteúdo e retorna o caminho absoluto dessa nova pasta.

    Args:
        zip_file_path (str): O caminho do arquivo .zip a ser analisado.

    Returns:
        str: O caminho do diretório temporário com os arquivos extraídos.
    """

    if not os.path.exists(zip_file_path):
        raise FileNotFoundError(
            "Erro: O arquivo não foi encontrado em " + zip_file_path
        )

    if not zipfile.is_zipfile(zip_file_path):
        raise ValueError(
            "Erro: O arquivo fornecido não é um .zip válido: " + zip_file_path
        )

    temp_directory = tempfile.mkdtemp(prefix="projeto_analise_")

    with zipfile.ZipFile(zip_file_path, "r") as zip_ref:
        zip_ref.extractall(temp_directory)

    return temp_directory


# Bloco de Teste Local
if __name__ == "__main__":
    caminho_teste_zip = "problema-01/dephunter/ingestion/projeto_teste.zip"

    try:
        pasta_criada = extract_project(caminho_teste_zip)
        print("Projeto extraído na pasta temporária:\n" + pasta_criada)
    except Exception as e:
        print(e)
