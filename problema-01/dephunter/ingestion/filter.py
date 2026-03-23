

from pathlib import Path

ALLOWED_EXTENSIONS = {".py", ".ipynb", ".lock"}
ALLOWED_FILENAMES = {"pyproject.toml", "requirements.txt"}

def file_filter(all_paths: list[str], paths_to_ignore: list[str]) -> list[str]:
    """
    Filtra os arquivos que serão levados para a etapa de parsing.

    Pega a lista de caminhos enviada pelo path_hunter e retorna uma lista de paths 
    apenas com os arquivos úteis. Ele ignora diretórios indesejados (como pastas de 
    tests e docs) e garante que apenas arquivos com extensões ou nomes permitidos passem.

    Args:
        all_paths (list[str]): Lista completa com os caminhos dos arquivos a serem analisados.
        paths_to_ignore (list[str]): Lista de strings com os nomes das pastas que devem ser ignoradas.

    Returns:
        list[str]: Lista contendo apenas os caminhos dos arquivos importantes que passaram no filtro.
    """
    important_files = []

    # Itera sobre todos os caminhos
    for path in all_paths:
        p = Path(path)
        ignore_path = False

        # Itera sobre os termos a serem ignorados e verifica se esse termo está presente no caminho atual
        for ignored in paths_to_ignore:
            if ignored in p.parts:
                ignore_path = True 
                break
        
        # Verifica se o arquivo é .py/.ipynb ou se é o pyproject ou o requirements
        if p.suffix not in ALLOWED_EXTENSIONS and p.name not in ALLOWED_FILENAMES:
            ignore_path = True

        # Caso passe as verificações, adiciona o caminho à lista de arquivos importantes
        if not ignore_path:
            important_files.append(path)

    # Retorna a lista de arquivos importantes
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
        ".venv/lib/python3.8/site-packages/__init__.py"
    ]
    diretoriosInuteis = ["tests", "docs", ".venv"]

    resultado = file_filter(caminhos, diretoriosInuteis)
    
    print ("\n Arquivos filtrados: ")
    for path in resultado:
        print(f"- {path}")
