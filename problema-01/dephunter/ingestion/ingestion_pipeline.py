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
        list[str]: Lista contendo apenas os caminhos absolutos dos arquivos filtrados.
    """

    # Se o usuário não escolheu nada na tela (None), usamos o padrão de fábrica.
    # Se ele escolheu, usamos a lista dele.
    if custom_paths_to_ignore is None:
        paths_to_ignore = DEFAULT_PATHS_TO_IGNORE
    else:
        paths_to_ignore = custom_paths_to_ignore

    print(f"📦 1. Extraindo o projeto '{zip_path}' para pasta temporária...")
    pasta_extraida = extract_project(zip_path)

    print("🔍 2. Caçando todos os arquivos do projeto...")
    todos_os_caminhos = hunt_paths(pasta_extraida)

    print("🧹 3. Filtrando diretórios indesejados e extensões incorretas...")
    arquivos_finais = file_filter(todos_os_caminhos, paths_to_ignore)

    print("✅ Ingestão finalizada com sucesso!\n")
    return arquivos_finais


# TESTE DO PIPELINE COMPLETO
if __name__ == "__main__":
    # Se não estiver rodando apenas arrume o caminho a partir de sua pasta raiz :))
    caminho_teste = "problema-01/dephunter/ingestion/projeto_fake.zip"
    try:
        # Testando como se o usuário não tivesse mexido na GUI (usando padrão)
        print("=== TESTE 1: Comportamento Padrão ===")
        resultado_padrao = run_ingestion(caminho_teste)

        for categoria, lista_arquivos in resultado_padrao.items():
            print(f"\n--- {categoria.upper()} ---")
            if not lista_arquivos:
                print("  (Vazio)")
            for arquivo in lista_arquivos:
                print(f"  -> {arquivo}")

        # Testando como se o usuário tivesse adicionado a pasta "src" na GUI para ignorar
        print("\n\n=== TESTE 2: Usuário alterando a regra na GUI ===")
        lista_do_usuario = ["tests", "docs", ".venv", "__pycache__", "src", "docks"]
        resultado_customizado = run_ingestion(
            caminho_teste, custom_paths_to_ignore=lista_do_usuario
        )

        for categoria, lista_arquivos in resultado_customizado.items():
            print(f"\n--- {categoria.upper()} ---")
            if not lista_arquivos:
                print("  (Vazio)")
            for arquivo in lista_arquivos:
                print(f"  -> {arquivo}")

    except Exception as e:
        print(f"Deu erro na fábrica: {e}")
