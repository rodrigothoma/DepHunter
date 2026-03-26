"""
Módulo de Orquestração (Pipeline) da Ingestão de Dados.

Funciona como o gerente da fábrica: ele liga as três máquinas
(Decompressor -> Hunter -> Filter) e faz o projeto fluir do .zip
até a lista final de arquivos úteis.
"""

from dephunter.ingestion.decompressor import extract_project
from dephunter.ingestion.path_hunter import hunt_paths
from dephunter.ingestion.filter import file_filter

from dephunter.constants import DEFAULT_PATHS_TO_IGNORE


def run_ingestion(
    zip_path: str, custom_paths_to_ignore: list[str] = None
) -> dict[str, list[str]]:
    """
    Orquestra toda a etapa de ingestão de um projeto .zip.

    Args:
        zip_path (str): Caminho para o arquivo .zip a ser analisado.
        custom_paths_to_ignore (list[str], opcional): Lista customizada do usuário vinda da GUI.
                                                      Se não for passada, usa o padrão.

    Returns:
        dict[str, list[str]]: Dicionário contendo os caminhos divididos por categoria.
    """

    if custom_paths_to_ignore is None:
        paths_to_ignore = DEFAULT_PATHS_TO_IGNORE
    else:
        paths_to_ignore = custom_paths_to_ignore

    print(f"📦 1. Extraindo o projeto '{zip_path}' para pasta temporária...")
    extracted_folder = extract_project(zip_path)

    print("🔍 2. Caçando todos os arquivos do projeto...")
    all_found_paths = hunt_paths(extracted_folder)

    print("🧹 3. Filtrando diretórios indesejados e extensões incorretas...")
    final_files = file_filter(all_found_paths, paths_to_ignore)

    print("✅ Ingestão finalizada com sucesso!\n")
    return final_files


# TESTE DO PIPELINE COMPLETO
if __name__ == "__main__":
    test_path = "problema-01/dephunter/ingestion/projeto_fake.zip"
    try:
        print("=== TESTE 1: Comportamento Padrão ===")
        default_result = run_ingestion(test_path)

        for category, file_list in default_result.items():
            print(f"\n--- {category.upper()} ---")
            if not file_list:
                print("  (Vazio)")
            for file in file_list:
                print(f"  -> {file}")

        print("\n\n=== TESTE 2: Usuário alterando a regra na GUI ===")
        user_list = ["tests", "docs", ".venv", "__pycache__", "src", "docks"]
        custom_result = run_ingestion(test_path, custom_paths_to_ignore=user_list)

        for category, file_list in custom_result.items():
            print(f"\n--- {category.upper()} ---")
            if not file_list:
                print("  (Vazio)")
            for file in file_list:
                print(f"  -> {file}")

    except Exception as e:
        print(f"Deu erro na fábrica: {e}")
