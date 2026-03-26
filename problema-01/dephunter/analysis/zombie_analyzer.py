"""
Módulo de Análise de Dependências Zumbis.

Responsável por cruzar as dependências declaradas nos arquivos de configuração
com os imports reais do código para encontrar pacotes sem uso.
"""

from dephunter.constants import PACKAGE_ALIASES


def normalize_package(name: str) -> str:
    """Normaliza nomes de pacotes usando aliases."""
    return PACKAGE_ALIASES.get(name, name)


def analyze_zombies(
    declared_dependencies: list[str], used_imports: list[str]
) -> list[str]:
    """
    Identifica dependências 'zumbis': pacotes que foram declarados,
    mas NUNCA foram importados no código-fonte.
    """

    # 🔥 Mapeia nome normalizado -> nome original
    declared_map = {normalize_package(dep): dep for dep in declared_dependencies}

    used_set = {normalize_package(imp) for imp in used_imports}

    # Comparação usando nomes normalizados
    zombies_normalized = set(declared_map.keys()) - used_set

    # 🔥 Retorna nomes ORIGINAIS (melhor pro report)
    zombies = [declared_map[z] for z in zombies_normalized]

    return sorted(zombies)


# TESTE COM "MOCK"
if __name__ == "__main__":
    print(" Iniciando verificação\n")

    mock_declared = [
        "requests",
        "pandas",
        "flask",
        "numpy",
        "python-dotenv",
        "scikit-learn",
    ]

    mock_used = [
        "requests",
        "pandas",
        "sklearn",  # 🔥 caso real
    ]

    print(f"Declaradas no TOML: {mock_declared}")
    print(f"Usadas no Código: {mock_used}\n")

    resultado_zumbis = analyze_zombies(mock_declared, mock_used)

    print(f"DEP. ZUMBIS ({len(resultado_zumbis)} encontradas):")
    for zumbi in resultado_zumbis:
        print(f"  - {zumbi}")
