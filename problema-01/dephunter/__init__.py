"""
DepHunter - Ferramenta de Análise Estática de Dependências Python.
"""

from .ingestion import run_ingestion
from .parsing import run_parsing
from .analysis import analyze_zombies
