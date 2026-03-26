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

from dephunter.parsing.import_parser import (
    extract_notebook_imports,
    extract_python_imports,
)
from dephunter.parsing.dep_parser import (
    read_requirements,
    read_pyproject,
    read_uv_lock,
    get_project_name,
)
from dephunter.parsing.pypi_client import get_pypi_info


def run_parsing(important_files: dict[str, list[str]]) -> dict:
    """
    Orquestra a extração de dependências e checagem de versões.

    Args:
        important_files: Dicionário vindo da etapa de Ingestão.

    Returns:
        Um dicionário completo para a etapa de Análise com chaves em inglês.
    """

    print("\n🕵️ DEBUG: O que a Ingestão encontrou de verdade?")
    print(important_files, "\n")

    used_imports = set()
    declared_dependencies = set()
    installed_versions = {}
    pypi_data = {}

    native_libs = sys.stdlib_module_names

    print("📖 1. Lendo os arquivos de código-fonte em busca de imports (AST)...")

    # Processa os scripts Python puros
    for path in important_files.get("source_code", []):
        resultado = extract_python_imports(path)
        if resultado and "imports" in resultado:
            for imp in resultado["imports"]:
                if imp not in native_libs:
                    used_imports.add(imp)

    # Processa os Notebooks Jupyter
    for path in important_files.get("notebooks", []):
        resultado = extract_notebook_imports(path)
        if resultado and "imports" in resultado:
            for imp in resultado["imports"]:
                if imp not in native_libs:
                    used_imports.add(imp)
    target_project_name = ""

    print("📋 2. Lendo os arquivos de configuração declarados...")
    # Lendo TOML
    for path in important_files.get("pyproject", []):
        # Usando as funções com nome novo
        target_project_name = get_project_name(path)
        deps = read_pyproject(path)
        declared_dependencies.update(deps)

    # Lendo Requirements
    for path in important_files.get("requirements", []):
        deps, versions = read_requirements(path)
        declared_dependencies.update(deps)
        installed_versions.update(versions)

    print("🔒 3. Lendo os arquivos de Lock (Versões Exatas)...")
    for path in important_files.get("lockfile", []):
        versions = read_uv_lock(path)
        installed_versions.update(versions)

    print("🌐 4. Consultando o PyPI para pegar as últimas versões e datas...")
    for package, current_version in installed_versions.items():
        if package == target_project_name:
            continue

        print(f"   -> Buscando dados de '{package}'...")
        recent_version, upload_date = get_pypi_info(package)

        pypi_data[package] = {
            "installed_version": current_version,
            "latest_version": recent_version,
            "latest_release_date": upload_date,
        }

    print("✅ Parsing finalizado com sucesso!\n")

    return {
        "used_imports": sorted(list(used_imports)),
        "declared_dependencies": sorted(list(declared_dependencies)),
        "installed_versions": installed_versions,
        "pypi_data": pypi_data,
    }
