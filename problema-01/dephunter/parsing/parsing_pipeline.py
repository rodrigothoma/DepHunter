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
        Um dicionário completo para a etapa de Análise com chaves em inglês.
    """

    used_imports = set()
    declared_dependencies = set()
    installed_versions = {}
    pypi_data = {}

    # Pega a lista de bibliotecas padrão do Python (ex: os, sys, datetime, json, re)
    native_libs = sys.stdlib_module_names

    print("📖 1. Lendo os arquivos de código-fonte em busca de imports (AST)...")
    for path in important_files.get("source_code", []):
        resultado = extrair_imports(path)
        if resultado and "imports" in resultado:
            for imp in resultado["imports"]:
                if imp not in native_libs:
                    used_imports.add(imp)

    # Variável dinâmica para guardar o nome do projeto alvo
    target_project_name = ""

    print("📋 2. Lendo os arquivos de configuração declarados...")
    # Lendo TOML
    for path in important_files.get("pyproject", []):
        target_project_name = obter_nome_projeto(path)
        deps = ler_pyproject(path)
        declared_dependencies.update(deps)

    # Lendo Requirements
    for path in important_files.get("requirements", []):
        deps, versions = ler_requirements(path)
        declared_dependencies.update(deps)
        installed_versions.update(versions)

    print("🔒 3. Lendo os arquivos de Lock (Versões Exatas)...")
    for path in important_files.get("lockfile", []):
        versions = ler_uv_lock(path)
        installed_versions.update(versions)

    print("🌐 4. Consultando o PyPI para pegar as últimas versões e datas...")
    for package, current_version in installed_versions.items():
        # Ignora o próprio pacote que estamos desenvolvendo
        if package == target_project_name:
            continue

        print(f"   -> Buscando dados de '{package}'...")
        recent_version, upload_date = obter_info_pypi(package)

        pypi_data[package] = {
            "installed_version": current_version,
            "latest_version": recent_version,
            "latest_release_date": upload_date,
        }

    print("✅ Parsing finalizado com sucesso!\n")

    # Entrega o pacote de dados redondinho para a Análise com chaves em INGLÊS!
    return {
        "used_imports": sorted(list(used_imports)),
        "declared_dependencies": sorted(list(declared_dependencies)),
        "installed_versions": installed_versions,
        "pypi_data": pypi_data,
    }


# BLOCO DE TESTE MOCK
if __name__ == "__main__":
    mock_ingestion_output = {
        "source_code": ["problema-01/dephunter/parsing/pypi_client.py"],
        "requirements": [],
        "pyproject": ["problema-01/pyproject.toml"],
        "lockfile": ["problema-01/uv.lock"],
    }

    try:
        resultado_parsing = run_parsing(mock_ingestion_output)

        print("=== RESULTADO DO PARSING PARA A ANÁLISE ===")
        print(f"Imports Usados no Código: {resultado_parsing['used_imports']}")
        print(f"Dependências Declaradas: {resultado_parsing['declared_dependencies']}")
        print("\nDetalhes do PyPI:")
        for pacote, info in resultado_parsing["pypi_data"].items():
            print(
                f"- {pacote}: Instalado [{info['installed_version']}] | Mais Recente [{info['latest_version']}] | Data [{info['latest_release_date']}]"
            )

    except Exception as e:
        print(f"Erro no teste: {e}")
