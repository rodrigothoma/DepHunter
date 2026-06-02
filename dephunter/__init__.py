"""
DepHunter - Ferramenta de Análise Estática de Dependências Python.
Exposição da API principal para Ingestão, Parsing, Análise e Relatórios.
"""

from .ingestion import run_ingestion
from .parsing import run_parsing
from .analysis import run_analysis
from .report import generate_json_report, generate_csv_report

# O que será importado ao usar "from dephunter import *"
__all__ = [
    "run_ingestion",
    "run_parsing",
    "run_analysis",
    "generate_json_report",
    "generate_csv_report",
]
