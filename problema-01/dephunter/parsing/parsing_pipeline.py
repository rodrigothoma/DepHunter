"""
Módulo de Orquestração (Pipeline) do Parsing.

Ele recebe o dicionário de arquivos categorizados da Ingestão e aciona
os leitores (parsers) para extrair:
1. Imports reais (código-fonte)
2. Dependências declaradas (pyproject.toml ou requirements.txt)
3. Versões exatas instaladas (uv.lock ou requirements.txt)
4. Informações de atualização no PyPI.
"""

import sys

from dephunter.parsing.import_parser import extrair_imports
from dephunter.parsing.dep_parser import (
    ler_requirements,
    ler_pyproject,
    ler_uv_lock,
    obter_nome_projeto,
)
from dephunter.parsing.pypi_client import obter_info_pypi


def run_parsing(important_files: dict[str, list[str]]) -> dict:
    """
    Orquestra a extração de dependências e checagem de versões.

    Args:
        important_files: Dicionário vindo da etapa de Ingestão.

    Returns:
        Um dicionário completo para a etapa de Análise.
    """

    imports_usados = set()
    dependencias_declaradas = set()
    versoes_instaladas = {}
    info_pypi = {}

    # Pega a lista de bibliotecas padrão do Python (ex: os, sys, datetime, json, re)
    # Precisamos disso para não considerar essas bibliotecas como "Fantasmas" ou pesquisar no PyPI
    libs_nativas = sys.stdlib_module_names

    print("📖 1. Lendo os arquivos de código-fonte em busca de imports (AST)...")
    for caminho in important_files.get("source_code", []):
        # NOTA: O AST do Python não lê .ipynb (Jupyter) nativamente.

        resultado = extrair_imports(caminho)
        if resultado and "imports" in resultado:
            for imp in resultado["imports"]:
                if imp not in libs_nativas:
                    imports_usados.add(imp)

    # Variável dinâmica para guardar o nome do projeto alvo
    nome_projeto = ""

    print("📋 2. Lendo os arquivos de configuração declarados...")
    # Lendo TOML
    for caminho in important_files.get("pyproject", []):
        nome_projeto = obter_nome_projeto(caminho)

        deps = ler_pyproject(caminho)
        dependencias_declaradas.update(deps)

    # Lendo Requirements (Pode conter dependências e versões exatas)
    for caminho in important_files.get("requirements", []):
        deps, versoes = ler_requirements(caminho)
        dependencias_declaradas.update(deps)
        versoes_instaladas.update(versoes)

    print("🔒 3. Lendo os arquivos de Lock (Versões Exatas)...")
    for caminho in important_files.get("lockfile", []):
        versoes = ler_uv_lock(caminho)
        versoes_instaladas.update(versoes)

    print("🌐 4. Consultando o PyPI para pegar as últimas versões e datas...")
    # Vamos consultar o PyPI apenas para as bibliotecas que achamos instaladas no lock
    # e que não sejam o próprio nome do nosso projeto (dephunter)
    for pacote, versao_atual in versoes_instaladas.items():
        # Ignora o próprio pacote que estamos desenvolvendo se ele estiver no lock
        if pacote == nome_projeto:
            continue

        print(f"   -> Buscando dados de '{pacote}'...")
        versao_recente, data_upload = obter_info_pypi(pacote)

        info_pypi[pacote] = {
            "versao_instalada": versao_atual,
            "versao_mais_recente": versao_recente,
            "data_lancamento_recente": data_upload,
        }

    print("✅ Parsing finalizado com sucesso!\n")

    # Entrega o pacote de dados redondinho para a Análise!
    return {
        "imports_usados": sorted(list(imports_usados)),
        "dependencias_declaradas": sorted(list(dependencias_declaradas)),
        "versoes_instaladas": versoes_instaladas,
        "dados_pypi": info_pypi,
    }


# BLOCO DE TESTE MOCK
if __name__ == "__main__":
    # Vamos simular a saída da Ingestão pegando arquivos reais do nosso projeto!
    mock_ingestion_output = {
        # Coloque o caminho de alguns arquivos .py do seu projeto aqui:
        "source_code": ["problema-01/dephunter/parsing/pypi_client.py"],
        "requirements": [],
        "pyproject": ["problema-01/pyproject.toml"],
        "lockfile": ["problema-01/uv.lock"],
    }

    try:
        resultado_parsing = run_parsing(mock_ingestion_output)

        print("=== RESULTADO DO PARSING PARA A ANÁLISE ===")
        print(f"Imports Usados no Código: {resultado_parsing['imports_usados']}")
        print(
            f"Dependências Declaradas: {resultado_parsing['dependencias_declaradas']}"
        )
        print("\nDetalhes do PyPI:")
        for pacote, info in resultado_parsing["dados_pypi"].items():
            print(
                f"- {pacote}: Instalado [{info['versao_instalada']}] | Mais Recente [{info['versao_mais_recente']}] | Data [{info['data_lancamento_recente']}]"
            )

    except Exception as e:
        print(f"Erro no teste: {e}")
