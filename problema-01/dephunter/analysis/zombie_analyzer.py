"""
Módulo de Análise de Dependências Zumbis.

Responsável por cruzar as dependências declaradas nos arquivos de configuração
com os imports reais do código para encontrar pacotes sem uso.
"""


def analyze_zombies(
    dependencias_declaradas: list[str], imports_usados: list[str]
) -> list[str]:
    """
    Identifica dependências 'zumbis': pacotes que foram declarados,
    mas NUNCA foram importados no código-fonte.

    Args:
        dependencias_declaradas (list[str]): Lista de pacotes do pyproject.toml/requirements.txt.
        imports_usados (list[str]): Lista de pacotes encontrados pelos imports no código.

    Returns:
        list[str]: Lista em ordem alfabética com os nomes das dependências zumbis.
    """
    # Converte as listas para conjuntos (sets) para usar a matemática do Python
    set_declaradas = set(dependencias_declaradas)
    set_usadas = set(imports_usados)

    zumbis = set_declaradas - set_usadas

    # Retorna uma lista em ordem alfabética dos "zumbis" encontrados
    return sorted(list(zumbis))


# TESTE COM "MOCK" PARA TESTAR SE TA FUNCIONANDO
if __name__ == "__main__":
    print(" Iniciando verificação\n")

    # Simulando o que o Parsing vai entregar
    dep_declaradas = ["requests", "pandas", "flask", "numpy", "python-dotenv"]
    dep_usadas = [
        "requests",
        "pandas",
    ]  # O dev usou requests e pandas, mas esqueceu o resto!

    print(f"Declaradas no TOML: {dep_declaradas}")
    print(f"Usadas no Código: {dep_usadas}\n")

    resultado_zumbis = analyze_zombies(dep_declaradas, dep_usadas)

    print(f"DEP. ZUMBIS ({len(resultado_zumbis)} encontradas):")
    for zumbi in resultado_zumbis:
        print(f"  - {zumbi}")
