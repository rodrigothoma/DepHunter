"""
Tests for the Zombie Dependencies Analysis module.
"""

from dephunter.analysis.zombie_analyzer import analyze_zombies


def test_analyze_zombies_finds_unused_package():
    """Tests the scenario where a declared package is never imported."""
    declared = ["requests", "pandas", "scikit-learn"]
    used = ["requests", "pandas"]

    zombies = analyze_zombies(declared, used)

    assert len(zombies) == 1
    assert zombies[0] == "scikit-learn"


def test_analyze_zombies_clean_project():
    """Tests a perfect project where everything declared is used."""
    declared = ["requests", "flask"]
    used = ["requests", "flask"]

    zombies = analyze_zombies(declared, used)

    assert len(zombies) == 0
    assert zombies == []


def test_analyze_zombies_with_aliases():
    """Tests if detection works even if the import uses an alias."""
    declared = ["scikit-learn", "PyYAML"]
    # In the code, the user did 'import sklearn' and 'import yaml'
    used = ["sklearn", "yaml"]

    # Since both lists mean the same thing, through normalization there should be no zombies
    zombies = analyze_zombies(declared, used)

    assert len(zombies) == 0
