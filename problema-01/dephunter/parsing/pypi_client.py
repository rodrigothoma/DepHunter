"""
Como o professor exigiu checar versões desatualizadas, esse script recebe o nome de uma biblioteca (ex: 'requests'),
conecta na API oficial do PyPI (https://pypi.org/pypi/NOME/json) usando a internet, e
retorna a versão mais recente e a data de lançamento. Ele não lê arquivos, só conversa com a API externa.
"""

import requests


def get_pypi_info(package_name: str):
    url = f"https://pypi.org/pypi/{package_name}/json"

    try:
        response = requests.get(url, timeout=5)  # Faz uma requisição HTTP do tipo GET

        if response.status_code == 200:

            api_data = (
                response.json()
            )  # Transforma o texto JSON em um Dicionário Python

            latest_version = api_data["info"][
                "version"
            ]  # Navega no Dicionário para extrair as chaves necessárias

            upload_date = api_data["releases"][latest_version][0]["upload_time"]

            return latest_version, upload_date

        else:
            return None, None

    except requests.RequestException as e:
        print(f"Erro ao conectar com o PyPI para o pacote {package_name}: {e}")
        return None, None


if __name__ == "__main__":
    version, date = get_pypi_info("requests")
    if version:
        print(f"Biblioteca: requests | Versão: {version} | Data: {date}")
    else:
        print("Biblioteca não encontrada")
