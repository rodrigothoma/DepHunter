"""
Módulo de Análise de Dependências Zumbis.

Responsável por cruzar as dependências declaradas nos arquivos de configuração
com os imports reais do código para encontrar pacotes sem uso.
"""

from dephunter.analysis.normalization import normalize_package


def analyze_zombies(
    declared_dependencies: list[str], used_imports: list[str]
) -> list[str]:
    """
    Identifica dependências 'zumbis': pacotes que foram declarados,
    mas NUNCA foram importados no código-fonte.
    """

    # Mapeia nome normalizado -> nome original
    declared_map = {normalize_package(dep): dep for dep in declared_dependencies}

    used_set = {normalize_package(imp) for imp in used_imports}

    # Comparação usando nomes normalizados
    zombies_normalized = set(declared_map.keys()) - used_set

    # Retorna nomes originais
    zombies = [declared_map[z] for z in zombies_normalized]

    return sorted(zombies)
