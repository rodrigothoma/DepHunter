"""
Como o professor exigiu checar versões desatualizadas, esse script recebe o nome de uma biblioteca (ex: 'requests'),
conecta na API oficial do PyPI (https://pypi.org/pypi/NOME/json) usando a internet, e
retorna a versão mais recente e a data de lançamento. Ele não lê arquivos, só conversa com a API externa.
"""

import requests
from typing import Optional
from dephunter.analysis.normalization import normalize_package

# Isto mantém um pool de conexões aberto,
# evitando o custo do handshake TCP/TLS a cada requisição.
http_session = requests.Session()

def get_pypi_info(package_name: str) -> tuple[Optional[str], Optional[str]]:
    """
    Consulta a API oficial do PyPI para extrair a versão mais recente e a data de lançamento.

    Args:
        package_name (str): O nome original do pacote conforme declarado no projeto.

    Returns:
        tuple[Optional[str], Optional[str]]: Uma tupla contendo (latest_version, upload_date).
                                             Retorna (None, None) se o pacote não existir ou houver falha de rede.
    """
    normalized = normalize_package(package_name)

    # Cria um fallback, que tenta primeiro o nome normalizado e,
    # se for diferente do original, adiciona o original à fila para casos de pacotes legados no PyPI.
    names_to_try = [normalized]
    if package_name not in names_to_try:
        names_to_try.append(package_name)

    for name in names_to_try:
        url = f"https://pypi.org/pypi/{name}/json"

        try:
            # Timeout estrito inserido para garantir que a pipeline principal
            # não trave infinitamente caso o servidor do PyPI fique instável.
            response = http_session.get(url, timeout=5)

            if response.status_code == 200:
                data = response.json()
                latest_version = data["info"]["version"]

                # Usando '.get()' é prevenido que o código quebre
                # caso a API do PyPI retorne o "releases" vazio para pacotes recém-criados.
                releases = data.get("releases", {}).get(latest_version, [])
                upload_date = releases[0].get("upload_time", "N/A") if releases else "N/A"

                return latest_version, upload_date

        except requests.RequestException:
            # Em caso de queda de rede local ou do PyPI,
            # interrompe a tentativa atual e passa para o próximo nome ou encerra a busca.
            continue

    return None, None


# TESTE ISOLADO
if __name__ == "__main__":
    print("Iniciando teste de conexão com o PyPI...")

    version, date = get_pypi_info("sklearn")

    if version:
        print(f"Sucesso -> Versão: {version} | Lançamento: {date}")
    else:
        print("Biblioteca não encontrada nos servidores.")
