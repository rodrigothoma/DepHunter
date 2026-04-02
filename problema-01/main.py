"""
Ponto de entrada principal do DepHunter.
Liga a Ingestão, o Parsing e a Análise em uma única esteira.
"""

from dephunter.ingestion.ingestion_pipeline import run_ingestion
from dephunter.parsing.parsing_pipeline import run_parsing
from dephunter.analysis.analysis_pipeline import run_analysis


def rodar_dephunter(caminho_zip: str):
    print("🚀 INICIANDO O DEP HUNTER 🚀\n")

    # 1. INGESTÃO
    print("📦 Fase 1: Ingestão de arquivos...")
    arquivos_categorizados = run_ingestion(caminho_zip)

    # 2. PARSING
    print("\n📖 Fase 2: Leitura de códigos e dependências...")
    dados_extraidos = run_parsing(arquivos_categorizados)

    # --- A MÁGICA DA INTEGRAÇÃO ---
    # Precisamos juntar a lista de nomes declarados com o dicionário de versões
    # para passar tudo mastigado para a pipeline de Análise.
    deps_para_analise = {}
    for dep in dados_extraidos["declared_deps"]:
        # Se achou a versão instalada, usa ela. Se não, avisa que é desconhecida.
        deps_para_analise[dep] = dados_extraidos["installed_versions"].get(
            dep, "Desconhecida"
        )
    # ------------------------------

    # 3. ANÁLISE
    print("\n🔬 Fase 3: Análise cruzada de dados...")
    relatorio = run_analysis(
        project_name=dados_extraidos.get("project_name", "projeto_desconhecido"),
        declared_dependencies_dict=deps_para_analise,
        used_dependencies_raw=dados_extraidos["raw_imports"],
        import_map=dados_extraidos["import_map"],
    )

    # 4. GERAÇÃO DE RELATÓRIOS
    print("\n💾 Fase 4: Gravando relatórios em disco...")
    from dephunter.report.json_reporter import generate_json_report
    from dephunter.report.csv_reporter import generate_csv_report

    generate_json_report(relatorio, "dephunter/report/reports/analise.json")
    generate_csv_report(relatorio, "dephunter/report/reports/analise.csv")

    # O GRANDE RELATÓRIO FINAL
    print("\n===============================================")
    print("📊 RELATÓRIO FINAL DE DEPENDÊNCIAS - DEPHUNTER")
    print("===============================================")
    print(
        f"📁 Projeto Analisado: {dados_extraidos.get('project_name', 'Nome não encontrado')}\n"
    )

    print("🧟 ZUMBIS (Declarados no config, mas NUNCA usados):")
    if relatorio["zombies"]:
        for zumbi in relatorio["zombies"]:
            print(f"  -> {zumbi}")
    else:
        print("  (✅ Nenhum zumbi encontrado! O pyproject está limpo.)")

    print("\n👻 FANTASMAS (Usados no código, mas NÃO declarados):")
    if relatorio["ghosts"]:
        for ghost, arquivos in relatorio["ghosts"].items():
            print(f"  -> {ghost}")
            for arq in arquivos:
                print(f"       📍 Encontrado em: {arq}")
    else:
        print("  (✅ Nenhum fantasma encontrado! Dependências corretas.)")

    print("\n⏳ DESATUALIZADOS (Baseado no PyPI):")
    if relatorio["outdated"]:
        for out in relatorio["outdated"]:
            if out.get("status") == "not_found":
                print(f"  -> {out['package']}: (❌ Não encontrado no PyPI)")
            else:
                print(
                    f"  -> {out['package']}: {out['current_version']} ➡️  {out['latest_version']} (Upload: {out['upload_date'][:10]})"
                )
    else:
        print("  (✅ Tudo atualizado ou versões não especificadas.)")
    print("===============================================\n")


if __name__ == "__main__":
    # Coloque aqui o caminho do .zip que você quer testar
    caminho_teste = "dephunter/ingestion/projeto_fake_2.zip"

    try:
        rodar_dephunter(caminho_teste)
    except Exception as e:
        print(f"❌ Ocorreu um erro na execução do DepHunter: {e}")
