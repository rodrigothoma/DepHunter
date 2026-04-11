"""file_utils.py
Utilitários de manipulação de arquivos compartilhados pelo módulo report.
"""

import os


def save_to_file(content: str, output_path: str) -> None:
    """
    Salva uma string em um arquivo, criando o diretório se necessário.

    Args:
        content: conteúdo a ser salvo.
        output_path: caminho do arquivo de destino.
    """
    os.makedirs(os.path.dirname(os.path.abspath(output_path)), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(content)
