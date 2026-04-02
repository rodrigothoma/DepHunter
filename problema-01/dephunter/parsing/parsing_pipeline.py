"""
Módulo de Orquestração do Parsing (Leitura de Dados).

Responsável por receber os arquivos categorizados na fase de ingestão,
extrair os imports diretos do código-fonte e mapear as dependências declaradas
e suas versões a partir dos arquivos de configuração do projeto.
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


def run_parsing(important_files: dict[str, list[str]]) -> dict:
    """
    Extrai todos os dados brutos do projeto.
    Lógica de filtragem e comparação delegada para o Analysis Pipeline.
    """
    import_map = {}
    declared_deps = set()
    installed_versions = {}

    print("📖 1. Extraindo imports dos arquivos de código...")

    # Processa scripts .py
    for path in important_files.get("source_code", []):
        result = extract_python_imports(path)
        if result and "imports" in result:
            for imp in result["imports"]:
                if imp not in import_map:
                    import_map[imp] = set()
                import_map[imp].add(result["arquivo"])

    # Processa notebooks .ipynb
    for path in important_files.get("notebooks", []):
        result = extract_notebook_imports(path)
        if result and "imports" in result:
            for imp in result["imports"]:
                if imp not in import_map:
                    import_map[imp] = set()
                import_map[imp].add(result["arquivo"])

    print("📋 2. Extraindo dependências declaradas e versões...")

    project_name = ""
    # Busca o nome do projeto e deps no TOML
    for path in important_files.get("pyproject", []):
        project_name = get_project_name(path)
        declared_deps.update(read_pyproject(path))

    # Busca deps e versões no requirements.txt
    for path in important_files.get("requirements", []):
        deps, versions = read_requirements(path)
        declared_deps.update(deps)
        installed_versions.update(versions)

    # Busca versões exatas no lockfile (prioridade sobre o requirements)
    for path in important_files.get("lockfile", []):
        lock_versions = read_uv_lock(path)
        installed_versions.update(lock_versions)

    print("✅ Parsing bruto finalizado!\n")

    return {
        "project_name": project_name,
        "raw_imports": list(import_map.keys()),
        "import_map": import_map,
        "declared_deps": list(declared_deps),
        "installed_versions": installed_versions,
    }
