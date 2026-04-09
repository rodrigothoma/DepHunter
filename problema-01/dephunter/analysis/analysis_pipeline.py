"""
Pipeline da Análise de Dependências.

Orquestra a análise cruzando os dados brutos extraídos do Parsing
para identificar dependências zumbis, fantasmas e desatualizadas,
filtrando bibliotecas nativas e o próprio projeto.
"""

from dephunter.analysis.zombie_analyzer import analyze_zombies
from dephunter.analysis.ghost_analyzer import analyze_ghosts
from dephunter.analysis.outdate_analyzer import analyze_outdated
from dephunter.analysis.native_analyzer import analyze_native, filter_import_map


def run_analysis(
    project_name: str,
    declared_dependencies_list: list[str],
    installed_versions_dict: dict[str, str],
    used_dependencies_raw: list[str],
    import_map: dict[str, list[str]],
) -> dict[str, list | dict]:
    """
    Orquestra toda a etapa de análise das dependências do projeto.

    Recebe os dados brutos do módulo de Parsing, limpa os imports
    (removendo bibliotecas nativas e o próprio projeto) e aciona
    os analisadores para gerar os dados do relatório final.

    Args:
        project_name (str): Nome do projeto sendo analisado.
        declared_dependencies_list (list[str]): Lista com todos os nomes dos pacotes declarados nas configurações.
        installed_versions_dict (dict[str, str]): Dicionário com as versões instaladas (pacote -> versão).
        used_dependencies_raw (list[str]): Lista com todos os imports encontrados no código-fonte.
        import_map (dict[str, list[str]]): Mapeamento de cada import para a lista de arquivos onde foi encontrado.

    Returns:
        dict[str, list | dict]: Dicionário contendo os resultados das análises estruturados pelas chaves:
                                'zombies' (list), 'ghosts' (dict) e 'outdated' (list).
    """
    # 0. Preparação de Dados
    print("0. Limpando imports nativos...")
    clean_used_dependencies = analyze_native(used_dependencies_raw, project_name)
    clean_import_map = filter_import_map(import_map, project_name)

    # 1. Análise de Zumbis
    print("1. Caçando pacotes Zumbis...")
    # Passamos a lista completa de pacotes declarados
    zombies = analyze_zombies(declared_dependencies_list, clean_used_dependencies)

    # 2. Análise de Fantasmas
    print("2. Procurando pacotes Fantasmas...")
    # Passamos a lista completa de pacotes declarados
    ghosts = analyze_ghosts(declared_dependencies_list, clean_import_map)

    # 3. Análise de Desatualizados
    print("3. Verificando pacotes Desatualizados...")
    # Passamos o dicionário de versões instaladas para o PyPI client
    outdated = analyze_outdated(installed_versions_dict)

    print("✅ Análise finalizada com sucesso!\n")

    return {"zombies": zombies, "ghosts": ghosts, "outdated": outdated}


if __name__ == "__main__":
    # Teste Mock Atualizado e Corrigido
    mock_project_name = "meu_projeto_top"

    # Declaradas (Lista de nomes extraídos do pyproject/requirements)
    mock_declared_list = ["requests", "pandas", "pacote_zumbi"]

    # Versões fixadas (Extraídas do lockfile ou requirements)
    mock_installed_versions = {
        "requests": "2.20.0", 
        "pandas": "2.0.0", 
        "pacote_zumbi": "1.0.0"
    }

    # Usadas (incluindo nativas que devem ser ignoradas)
    mock_used_raw = [
        "requests",
        "pandas",
        "os",  # Deve sumir
        "sys",  # Deve sumir
        "math",  # Deve sumir
        "biblioteca_fantasma",  # Vai ser detectada!
    ]

    # Mapeamento de arquivos (Obrigatório para o Ghost Analyzer)
    mock_import_map = {
        "requests": ["api.py", "main.py"],
        "pandas": ["data.py"],
        "os": ["main.py"],
        "sys": ["config.py"],
        "math": ["calc.py"],
        "biblioteca_fantasma": ["utils.py"],
    }

    try:
        print("--- TESTE DA PIPELINE DE ANÁLISE ---")
        analysis_result = run_analysis(
            project_name=mock_project_name,
            declared_dependencies_list=mock_declared_list,
            installed_versions_dict=mock_installed_versions,
            used_dependencies_raw=mock_used_raw,
            import_map=mock_import_map
        )

        for category, packages in analysis_result.items():
            print(f"\n--- {category.upper()} ---")
            if not packages:
                print("  (Nenhum encontrado)")
            elif isinstance(packages, list):
                for pkg in packages:
                    print(f"  -> {pkg}")
            elif isinstance(packages, dict):
                for pkg, details in packages.items():
                    print(f"  -> {pkg} encontrado em: {details}")

    except Exception as erro:
        print(f"Houve um erro na análise: {erro}")
