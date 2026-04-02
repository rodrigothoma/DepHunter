"""
Pipeline da Análise de Dependências.

Ela pega as dependências declaradas no pyproject e as usadas no código e aciona
os três analysers, Zombie, Ghost e Outdate, para gerar o relatório.
"""

from dephunter.analysis.zombie_analyzer import analyze_zombies
from dephunter.analysis.ghost_analyzer import analyze_ghosts
from dephunter.analysis.outdate_analyzer import analyze_outdated
from dephunter.analysis.native_analyzer import analyze_native, filter_import_map


def run_analysis(
    project_name: str,
    declared_dependencies_dict: dict[str, str],
    used_dependencies_raw: list[str],
    import_map: dict,
) -> dict[str, list]:
    """
    Orquestra toda a etapa de análise das dependências do projeto Dephunter.
    """
    # 0. Preparação de Dados
    # Extrai apenas os nomes para os analisadores de Zumbi e Fantasma
    declared_names = list(declared_dependencies_dict.keys())

    # Limpa os imports reais tirando os nativos do Python e do próprio projeto
    print("0. Limpando imports nativos...")
    clean_used_dependencies = analyze_native(used_dependencies_raw, project_name)

    clean_import_map = filter_import_map(import_map, project_name)

    # 1. Análise de Zumbis
    print("1. Caçando pacotes Zumbis...")
    zombies = analyze_zombies(declared_names, clean_used_dependencies)

    # 2. Análise de Fantasmas
    print("2. Procurando pacotes Fantasmas...")
    ghosts = analyze_ghosts(declared_names, clean_import_map)

    # 3. Análise de Desatualizados
    print("3. Verificando pacotes Desatualizados...")
    # Passamos o dicionário original com as versões aqui!
    outdated = analyze_outdated(declared_dependencies_dict)

    print("✅ Análise finalizada com sucesso!\n")

    return {"zombies": zombies, "ghosts": ghosts, "outdated": outdated}


if __name__ == "__main__":
    # Teste Mock Atualizado e Corrigido
    mock_project_name = "meu_projeto_top"

    # Declaradas agora precisam ser um dicionário (Nome -> Versão)
    mock_declared = {"requests": "2.20.0", "pandas": "2.0.0", "pacote_zumbi": "1.0.0"}

    # Usadas (incluindo nativas que devem ser ignoradas)
    mock_used_raw = [
        "requests",
        "pandas",
        "os",  # Deve sumir
        "sys",  # Deve sumir
        "math",  # Deve sumir
        "biblioteca_fantasma",  # Vai ser detectada!
    ]

    try:
        print("--- TESTE DA PIPELINE DE ANÁLISE ---")
        analysis_result = run_analysis(mock_project_name, mock_declared, mock_used_raw)

        for category, packages in analysis_result.items():
            print(f"\n--- {category.upper()} ---")
            if not packages:
                print("  (Nenhum encontrado)")
            for pkg in packages:
                print(f"  -> {pkg}")

    except Exception as erro:
        print(f"Houve um erro na análise: {erro}")
