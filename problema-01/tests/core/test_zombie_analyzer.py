"""
Tests for the Zombie Dependencies Analysis module.
"""

from dephunter.analysis.zombie_analyzer import analyze_zombies


def test_analyze_zombies_finds_unused_package():
    """Testa o cenário onde há um pacote declarado que nunca foi importado."""
    declared = ["requests", "pandas", "scikit-learn"]
    used = ["requests", "pandas"]

    zombies = analyze_zombies(declared, used)

    assert len(zombies) == 1
    assert zombies[0] == "scikit-learn"


def test_analyze_zombies_clean_project():
    """Testa um projeto perfeito onde tudo que foi declarado é usado."""
    declared = ["requests", "flask"]
    used = ["requests", "flask"]

    zombies = analyze_zombies(declared, used)

    assert len(zombies) == 0
    assert zombies == []


def test_analyze_zombies_with_aliases():
    """Testa se a detecção funciona mesmo se o import usar um alias."""
    declared = ["scikit-learn", "PyYAML"]
    # No código, o usuário fez 'import sklearn' e 'import yaml'
    used = ["sklearn", "yaml"]

    # Como as duas listas significam a mesma coisa, através do normalization não é pra ter zumbis
    zombies = analyze_zombies(declared, used)

    assert len(zombies) == 0
