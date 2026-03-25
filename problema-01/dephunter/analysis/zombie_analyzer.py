"""
Módulo de Análise de Dependências Zumbis.

Responsável por cruzar as dependências declaradas nos arquivos de configuração
com os imports reais do código para encontrar pacotes sem uso.
"""


def analyze_zombies(
    declared_dependencies: list[str], used_imports: list[str]
) -> list[str]:
    """
    Identifica dependências 'zumbis': pacotes que foram declarados,
    mas NUNCA foram importados no código-fonte.

    Args:
        declared_dependencies (list[str]): Lista de pacotes do pyproject.toml/requirements.txt.
        used_imports (list[str]): Lista de pacotes encontrados pelos imports no código.

    Returns:
        list[str]: Lista em ordem alfabética com os nomes das dependências zumbis.
    """
    # Converte as listas para conjuntos (sets) para usar a matemática do Python
    declared_set = set(declared_dependencies)
    used_set = set(used_imports)

    zombies = declared_set - used_set

    # Retorna uma lista em ordem alfabética dos "zumbis" encontrados
    return sorted(list(zombies))


# TESTE COM "MOCK" PARA TESTAR SE TA FUNCIONANDO
if __name__ == "__main__":
    print(" Iniciando verificação\n")

    # Simulando o que o Parsing vai entregar
    mock_declared = ["requests", "pandas", "flask", "numpy", "python-dotenv"]
    mock_used = [
        "requests",
        "pandas",
    ]  # O dev usou requests e pandas, mas esqueceu o resto!

    print(f"Declaradas no TOML: {mock_declared}")
    print(f"Usadas no Código: {mock_used}\n")

    resultado_zumbis = analyze_zombies(mock_declared, mock_used)

    print(f"DEP. ZUMBIS ({len(resultado_zumbis)} encontradas):")
    for zumbi in resultado_zumbis:
        print(f"  - {zumbi}")
