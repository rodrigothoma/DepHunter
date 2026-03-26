"""
Como o professor exigiu checar versões desatualizadas, esse script recebe o nome de uma biblioteca (ex: 'requests'),
conecta na API oficial do PyPI (https://pypi.org/pypi/NOME/json) usando a internet, e
retorna a versão mais recente e a data de lançamento. Ele não lê arquivos, só conversa com a API externa.
"""

import requests
from dephunter.analysis.normalization import normalize_package


def get_pypi_info(package_name: str):
    normalized = normalize_package(package_name)

    print(f"\n🔍 Buscando pacote: '{package_name}' (normalizado: '{normalized}')")

    names_to_try = []

    if normalized != package_name:
        names_to_try.append(normalized)

    names_to_try.append(package_name)

    for name in names_to_try:
        url = f"https://pypi.org/pypi/{name}/json"

        print(f"   🌐 Tentando PyPI com nome: '{name}'")

        try:
            response = requests.get(url, timeout=5)

            if response.status_code == 200:
                data = response.json()

                latest_version = data["info"]["version"]

                releases = data.get("releases", {}).get(latest_version, [])
                if releases:
                    upload_date = releases[0].get("upload_time", "N/A")
                else:
                    upload_date = "N/A"

                print(f"   ✅ Encontrado: {name}")
                print(f"      📦 Versão mais recente: {latest_version}")
                print(f"      📅 Data de upload: {upload_date}")

                return latest_version, upload_date

            else:
                print(
                    f"   ❌ Não encontrado com '{name}' (status {response.status_code})"
                )

        except requests.RequestException as e:
            print(f"   ⚠️ Erro ao conectar com '{name}': {e}")
            continue

    print(f"   🚫 Pacote '{package_name}' não encontrado no PyPI")
    return None, None


if __name__ == "__main__":
    version, date = get_pypi_info("sklearn")  # bom pra testar alias
    if version:
        print(f"\n🎯 Resultado final -> Versão: {version} | Data: {date}")
    else:
        print("\n❌ Biblioteca não encontrada")
