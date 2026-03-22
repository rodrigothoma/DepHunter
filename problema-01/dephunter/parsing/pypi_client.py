"Como o professor exigiu checar versões desatualizadas, esse script recebe o nome de uma biblioteca (ex: 'requests'),"
"conecta na API oficial do PyPI (https://pypi.org/pypi/NOME/json) usando a internet, e "
"retorna a versão mais recente e a data de lançamento. Ele não lê arquivos, só conversa com a API externa."

import requests

nome_pacote = "pypi"

def obter_info_pypi(nome_pacote):

    url = f"https://pypi.org/pypi/{nome_pacote}/json"

    try:
        # Requisição HTTP do tipo GET
        resposta = requests.get(url, timeout=5)

        if resposta.status_code == 200:

            dados = resposta.json()  #Transforma o texto JSON em um Dicionário Python

            versao_recente = dados['info']['version'] #Navega no Dicionário para extrair as chaves necessárias

            data_lancamento = dados['releases'][versao_recente][0]['upload_time']

            return versao_recente, data_lancamento

        else:
            return None, None

    except requests.RequestException as e:
        print(f"Erro ao conectar com o PyPI para o pacote {nome_pacote}: {e}")
        return None, None


versao, data = obter_info_pypi("requests")
if versao:
    print(f"Pacote: requests | Versão: {versao} | Data: {data}")
else:
    print("Pacote não encontrado")
