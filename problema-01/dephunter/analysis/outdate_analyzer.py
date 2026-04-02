"""
Módulo de Análise de Dependências Desatualizadas.

Responsável por consultar a API do PyPI e verificar se as versões das
dependências locais do projeto estão obsoletas em relação aos lançamentos mais recentes.
"""

from packaging.version import parse
from dephunter.parsing.pypi_client import get_pypi_info


def analyze_outdated(local_dependencies: dict) -> list:
    """
    Cruza as versões locais das dependências com os dados do PyPI.
    Ignora pacotes sem versão definida ("Desconhecida").
    """
    outdated_packages = []

    for package_name, current_version in local_dependencies.items():
        if current_version == "Desconhecida":
            continue  # Pula esse pacote porque não temos como comparar

        latest_version, upload_date = get_pypi_info(package_name)

        if not latest_version:
            outdated_packages.append({"package": package_name, "status": "not_found"})
            continue

        if parse(current_version) < parse(latest_version):
            outdated_packages.append(
                {
                    "package": package_name,
                    "current_version": current_version,
                    "latest_version": latest_version,
                    "upload_date": upload_date,
                }
            )

    return outdated_packages


if __name__ == "__main__":
    # Teste manual para ver se a mágica acontece
    test_deps = {"requests": "2.20.0"}

    print("\n🚀 Iniciando teste do analisador de versões...")
    resultados = analyze_outdated(test_deps)

    if resultados:
        print(f"✅ Sucesso! Encontrado: {resultados}")
    else:
        print("🤔 Nenhum pacote desatualizado ou erro na conexão.")
