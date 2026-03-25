"Como o professor exigiu checar versões desatualizadas, esse script recebe o nome de uma biblioteca (ex: 'requests'),"

"conecta na API oficial do PyPI (https://pypi.org/pypi/NOME/json) usando a internet, e "
"retorna a versão mais recente e a data de lançamento. Ele não lê arquivos, só conversa com a API externa."

import requests


def obter_info_pypi(biblioteca):

    url = f"https://pypi.org/pypi/{biblioteca}/json"

    try:
        resposta = requests.get(url, timeout=5)  # Faz uma requisição HTTP do tipo GET

        if resposta.status_code == 200:

            dicionario_api = (
                resposta.json()
            )  # Transforma o texto JSON em um Dicionário Python

            versao_recente = dicionario_api["info"][
                "version"
            ]  # Navega no Dicionário para extrair as chaves necessárias

            data_upload = dicionario_api["releases"][versao_recente][0]["upload_time"]

            return versao_recente, data_upload

        else:
            return None, None

    except requests.RequestException as e:
        print(f"Erro ao conectar com o PyPI para o pacote {biblioteca}: {e}")
        return None, None


# Coloque o teste dentro do if __name__ == "__main__":
if __name__ == "__main__":
    versao, data = obter_info_pypi("requests")
    if versao:
        print(f"Biblioteca: requests | Versão: {versao} | Data: {data}")
    else:
        print("Biblioteca não encontrada")
