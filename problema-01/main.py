"""
Ponto de entrada principal do DepHunter.
Liga a Ingestão, o Parsing e a Análise em uma única esteira.
"""

from dephunter.ingestion.ingestion_pipeline import run_ingestion
from dephunter.parsing.parsing_pipeline import run_parsing
from dephunter.analysis.zombie_analyzer import analyze_zombies


def rodar_dephunter(caminho_zip: str):
    print("🚀 INICIANDO O DEP HUNTER 🚀\n")

    arquivos_categorizados = run_ingestion(caminho_zip)

    dados_extraidos = run_parsing(arquivos_categorizados)

    # Agora sim! Chaves do dicionário em inglês e parâmetros em inglês. Tudo perfeito!
    zumbis = analyze_zombies(
        declared_dependencies=dados_extraidos["declared_dependencies"],
        used_imports=dados_extraidos["used_imports"],
    )

    # O GRANDE RELATÓRIO
    print("\n===============================================")
    print("📊 RELATÓRIO PARCIAL DE DEPENDÊNCIAS")
    print("===============================================")
    print(f"📦 Dependências Declaradas: {dados_extraidos['declared_dependencies']}")
    print(f"📖 Imports Usados no Código: {dados_extraidos['used_imports']}")
    print(f"🧟 ZUMBIS ENCONTRADOS: {zumbis}")
    print("===============================================\n")


if __name__ == "__main__":
    # Se quiser testar aí muda o caminho partindo da raiz do seu, o meu está repo_dephunter/problema-01../..
    caminho_teste = "problema-01/dephunter/ingestion/projeto_fake.zip"

    try:
        rodar_dephunter(caminho_teste)
    except Exception as e:
        print(f"Ocorreu um erro na execução do DepHunter: {e}")
