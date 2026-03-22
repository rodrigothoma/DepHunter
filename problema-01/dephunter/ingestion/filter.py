"Pega a lista de caminhos enviadas pelo path_hunter, e filtra para uma array de paths dos arquivos que serão levados a etapa de parsing, apenas os arquivos úteis"
"ignorando as pastas de tests e docs"

def file_filter(all_paths, paths_to_ignore):
    important_files = []

    # Itera sobre todos os caminhos
    for path in all_paths:
        ignore_path = False

        # Itera sobre os termos a serem ignorados e verifica se esse termo está presente no caminho atual
        for ignore in paths_to_ignore:
            if ignore in path:
                ignore_path = True 
                break

        # Caso não presente, adiciona o caminho à lista de arquivos importantes
        if not ignore_path:
            important_files.append(path)

    # Retorna a lista de arquivos importantes
    return important_files



# TESTE COM "MOCK" PARA O FILE FILTER, PARA TESTAR SE ELE REALMENTE IGNORA OS PATHS INUTEIS COMO POR EXEMPLO: TESTS E DOCS
if __name__ == "__main__":
    caminhos = [
        "projetodeteste/main.py",
        "projetodeteste/utils.py",
        "tests/test_main.py",
        "docs/usage.md",
        "requirements.txt"
    ]
    diretoriosInuteis = ["tests", "docs", ".venv"]

    resultado = file_filter(caminhos, diretoriosInuteis)
    
    print ("\n Arquivos filtrados: ")
    for path in resultado:
        print(f"- {path}")
