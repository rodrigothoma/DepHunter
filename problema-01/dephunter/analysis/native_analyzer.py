"""
Módulo de Filtragem de Imports Nativos e do Próprio Projeto.

Responsável por limpar a lista de imports brutos, removendo o que pertence
à biblioteca padrão do Python e o que é o próprio nome do projeto analisado.
"""

import sys
from dephunter.analysis.normalization import normalize_package


def filter_native_and_project(raw_imports: list[str], project_name: str) -> list[str]:
    """
    Remove bibliotecas nativas e o próprio projeto da lista de imports.
    """
    # Pega a lista oficial de módulos nativos da versão do Python que está rodando
    native_libs = sys.stdlib_module_names

    clean_imports = []

    # Normaliza o nome do projeto para comparação
    normalized_project = normalize_package(project_name)

    for imp in raw_imports:
        norm_imp = normalize_package(imp)

        # 1. Verifica se é uma biblioteca nativa do Python
        if norm_imp in native_libs:
            continue

        # 2. Verifica se é o próprio projeto
        if norm_imp == normalized_project:
            continue

        clean_imports.append(imp)

    return sorted(list(set(clean_imports)))


# BLOCO DE TESTE MOCK
if __name__ == "__main__":
    print("🧪 Testando Native Analyzer...")

    mock_raw = ["os", "sys", "pandas", "requests", "projeto_fake", "math", "json"]
    mock_project = "projeto_fake"

    resultado = filter_native_and_project(mock_raw, mock_project)

    print(f"Brutos: {mock_raw}")
    print(f"Limpos (Apenas externos): {resultado}")
    # Esperado: ['pandas', 'requests']
