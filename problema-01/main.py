"""
Ponto de entrada principal do DepHunter.
Liga a Ingestão, o Parsing e a Análise em uma única esteira.
"""

from dephunter import run_ingestion, run_parsing, analyze_zombies


def rodar_dephunter(caminho_zip: str):
    print("🚀 INICIANDO O DEP HUNTER 🚀\n")

    arquivos_categorizados = run_ingestion(caminho_zip)

    dados_extraidos = run_parsing(arquivos_categorizados)

    zumbis = analyze_zombies(
        declared_dependencies=dados_extraidos["declared_deps"],
        used_imports=dados_extraidos["raw_imports"],
    )

    # O GRANDE RELATÓRIO
    print("\n===============================================")
    print("📊 RELATÓRIO PARCIAL DE DEPENDÊNCIAS")
    print("===============================================")
    # Ajustando as chaves para os nomes que vêm do parsing_pipeline
    print(f"📦 Dependências Declaradas: {dados_extraidos['declared_deps']}")
    print(f"📖 Imports Usados no Código: {dados_extraidos['raw_imports']}")
    print(f"🧟 ZUMBIS ENCONTRADOS: {zumbis}")
    print("===============================================\n")


if __name__ == "__main__":
    caminho_teste = "dephunter/ingestion/projeto_fake_2.zip"

    try:
        rodar_dephunter(caminho_teste)
    except Exception as e:
        print(f"Ocorreu um erro na execução do DepHunter: {e}")
