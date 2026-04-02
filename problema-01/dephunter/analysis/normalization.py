"""
Módulo de Normalização de Nomes de Pacotes.

Responsável por padronizar os nomes das bibliotecas (ex: 'sklearn' para 'scikit-learn',
ou remover letras maiúsculas) para garantir comparações exatas entre os analisadores.
"""

from dephunter.constants import PACKAGE_ALIASES


def normalize_package(name: str) -> str:
    """
    Padroniza o nome do pacote para comparações seguras.
    1. 'os.path' -> 'os'
    2. 'Pandas' -> 'pandas'
    3. 'sklearn' -> 'scikit-learn'
    """
    if not name:
        return ""

    base_name = name.split(".")[0].lower().strip()

    # Traduz apelido se existir na nossa constante
    return PACKAGE_ALIASES.get(base_name, base_name)
