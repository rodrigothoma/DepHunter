"""
Módulo de Análise de Dependências Fantasmas.

Responsável por encontrar pacotes que são importados e usados no código,
mas NÃO estão declarados nos arquivos de configuração do projeto.
"""

from dephunter.analysis.normalization import normalize_package


def analyze_ghosts(declared_dependencies: list[str], import_map: dict) -> dict:
    """
    Identifica dependências 'fantasmas' usando nomes normalizados para evitar falsos positivos.

    Args:
        declared_dependencies (list[str]): Lista de pacotes declarados nos arquivos de configuração.
        import_map (dict): Dicionário mapeando os imports brutos para a lista de arquivos onde aparecem.

    Returns:
        dict: Dicionário mapeando o nome do pacote fantasma para a lista de arquivos onde foi encontrado.
    """
    declared_normalized = {normalize_package(dep) for dep in declared_dependencies}
    used_normalized = {normalize_package(imp) for imp in import_map.keys()}

    ghosts_normalized = used_normalized - declared_normalized

    ghost_report = {}
    for ghost in ghosts_normalized:
        files_where_used = []
        # Procura no mapa original quais arquivos importaram esse fantasma
        for raw_imp, arquivos in import_map.items():
            if normalize_package(raw_imp) == ghost:
                files_where_used.extend(arquivos)

        ghost_report[ghost] = sorted(list(set(files_where_used)))

    return ghost_report


# MOCK TEST BLOCK
if __name__ == "__main__":
    print(" Iniciando caçada aos Fantasmas...\n")

    mock_declared = ["requests", "pandas", "scikit-learn"]
    mock_used = {
        "requests": ["file1.py"],
        "pandas": ["file1.py"],
        "flask": ["file2.py", "file4.py"],
        "numpy": ["file2.py"],
        "sklearn": ["file3.py"],
    }

    print(f"Declaradas no config: {mock_declared}")
    print(f"Usadas no código: {mock_used}\n")

    ghost_results = analyze_ghosts(mock_declared, mock_used)

    print(f"DEP. FANTASMAS ({len(ghost_results)} encontradas):")
    for ghost, arquivos in ghost_results.items():
        print(f"  - {ghost}")
        for arq in arquivos:
            print(f"      📍 Encontrado em: {arq}")
