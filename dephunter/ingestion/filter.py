"Pega a lista de caminhos enviadas pelo path_hunter, e filtra para uma array de paths dos arquivos que serão levados a etapa de parsing, apenas os arquivos úteis"
"ignorando as pastas de tests e docs"

def file_filter(all_paths, paths_to_ignore):
    important_files = []
    for path in all_paths:
        ignore_path = False
        for ignore in paths_to_ignore:
            if ignore in path:
                ignore_path = True
                break
        if not ignore_path:
            important_files.append(path)
    return important_files



# TESTE COM MOCK PARA O FILE FILTER, PARA TESTAR SE ELE REALMENTE IGNORA OS PATHS INUTEIS COMO TESTS E DOCS :)
if __name__ == "__main__":
    all_paths = [
        "projetodeteste/main.py",
        "projetodeteste/utils.py",
        "tests/test_main.py",
        "docs/usage.md",
        "requirements.txt"
    ]
    paths_to_ignore = ["tests", "docs"]

    resultado = file_filter(all_paths, paths_to_ignore)
    
    print ("\n Arquivos filtrados: ")
    for path in resultado:
        print(f"- {path}")
