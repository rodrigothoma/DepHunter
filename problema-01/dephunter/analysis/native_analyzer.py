"""
Módulo de Filtragem de Imports Nativos e do Próprio Projeto.

Responsável por limpar a lista de imports brutos, removendo o que pertence
à biblioteca padrão do Python e o que é o próprio nome do projeto analisado.
"""

import sys
from dephunter.analysis.normalization import normalize_package


def analyze_native(raw_imports: list[str], project_name: str) -> list[str]:
    """
    Remove bibliotecas nativas e o próprio projeto da lista de imports.
    """
    native_libs = sys.stdlib_module_names
    clean_imports = []
    normalized_project = normalize_package(project_name)

    for imp in raw_imports:
        norm_imp = normalize_package(imp)

        if norm_imp in native_libs:
            continue
        if norm_imp == normalized_project:
            continue

        clean_imports.append(imp)

    return sorted(list(set(clean_imports)))


def filter_import_map(import_map: dict, project_name: str) -> dict:
    """
    Limpa o dicionário de imports mapeados, removendo as chaves que
    pertencem a bibliotecas nativas ou ao próprio projeto.
    """
    native_libs = sys.stdlib_module_names
    normalized_project = normalize_package(project_name)

    clean_map = {}
    for imp, arquivos in import_map.items():
        norm_imp = normalize_package(imp)

        # Ignora se for nativo ou o próprio projeto
        if norm_imp in native_libs or norm_imp == normalized_project:
            continue

        clean_map[imp] = arquivos

    return clean_map


# BLOCO DE TESTE MOCK
if __name__ == "__main__":
    print("🧪 Testando Native Analyzer...")

    mock_raw = ["os", "sys", "pandas", "requests", "projeto_fake", "math"]
    mock_map = {
        "os": ["main.py"],
        "pandas": ["analise.ipynb"],
        "projeto_fake": ["utils.py"],
    }
    mock_project = "projeto_fake"

    print("\n--- Teste de Lista ---")
    resultado_lista = analyze_native(mock_raw, mock_project)
    print(f"Limpos: {resultado_lista}")

    print("\n--- Teste de Mapa ---")
    resultado_mapa = filter_import_map(mock_map, mock_project)
    print(f"Mapa Limpo: {resultado_mapa}")
