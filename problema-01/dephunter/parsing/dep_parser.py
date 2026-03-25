import re
import tomllib


def ler_requirements(caminho_arquivo: str) -> tuple[list[str], dict[str, str]]:
    """
    Lê um requirements.txt.
    Retorna uma tupla com:
    1. Lista de dependências declaradas (ex: ['requests', 'pandas'])
    2. Dicionário com versões exatas, se houver '==' (ex: {'pandas': '2.0.0'})
    """
    declaradas = []
    versoes_exatas = {}
    try:
        with open(caminho_arquivo, "r", encoding="utf-8") as f:
            for linha in f:
                linha = linha.strip()
                if not linha or linha.startswith("#"):
                    continue

                # Pega apenas o nome limpo
                nome = re.split(r"[=<>~!]", linha)[0].strip()
                if nome:
                    declaradas.append(nome)

                    # Se o requirements travou a versão com '==', guarda para usar na API do PyPI
                    if "==" in linha:
                        versao = linha.split("==")[1].split(";")[0].strip()
                        versoes_exatas[nome] = versao

    except Exception as e:
        print(f"Erro ao ler {caminho_arquivo}: {e}")

    return declaradas, versoes_exatas


def ler_pyproject(caminho_arquivo: str) -> list[str]:
    """
    Lê um pyproject.toml.
    Extrai apenas os nomes das dependências declaradas no bloco [project.dependencies].
    """
    declaradas = []
    try:
        # tomllib exige leitura em modo binário ('rb')
        with open(caminho_arquivo, "rb") as f:
            dados = tomllib.load(f)

        # Navega no dicionário gerado pelo TOML: project -> dependencies
        deps = dados.get("project", {}).get("dependencies", [])

        for dep in deps:
            # dep pode ser algo como "requests>=2.32.5", pegamos só "requests"
            nome = re.split(r"[=<>~!]", dep)[0].strip()
            if nome:
                declaradas.append(nome)

    except Exception as e:
        print(f"Erro ao ler {caminho_arquivo}: {e}")

    return declaradas


def ler_uv_lock(caminho_arquivo: str) -> dict[str, str]:
    """
    Lê um uv.lock.
    Extrai o nome do pacote e a versão EXATA instalada.
    Retorna um dicionário: {'requests': '2.32.5', 'urllib3': '2.6.3'}
    """
    versoes_exatas = {}
    try:
        with open(caminho_arquivo, "rb") as f:
            dados = tomllib.load(f)

        pacotes = dados.get("package", [])

        for pacote in pacotes:
            nome = pacote.get("name")
            versao = pacote.get("version")
            if nome and versao:
                # O uv.lock traz todas as dependências (incluindo as indiretas)
                versoes_exatas[nome] = versao

    except Exception as e:
        print(f"Erro ao ler {caminho_arquivo}: {e}")

    return versoes_exatas


def obter_nome_projeto(caminho_arquivo: str) -> str:
    """
    Lê o pyproject.toml e descobre qual é o nome do projeto que está sendo analisado.
    """
    try:
        with open(caminho_arquivo, "rb") as f:
            dados = tomllib.load(f)

        # Pega o valor de [project][name]. Se não achar, retorna uma string vazia.
        return dados.get("project", {}).get("name", "")

    except Exception as e:
        print(f"Erro ao tentar ler o nome do projeto em {caminho_arquivo}: {e}")
        return ""


# --- BLOCO DE TESTES ---
if __name__ == "__main__":
    print("--- Testando os Parsers de Configuração ---")

    # Você pode testar apontando para os SEUS próprios arquivos do projeto para ver funcionando!
    caminho_seu_toml = "problema-01/pyproject.toml"  # Ajuste o caminho se precisar
    caminho_seu_lock = "problema-01/uv.lock"  # Ajuste o caminho se precisar

    print("\nLendo pyproject.toml (Dependências Declaradas):")
    declaradas_toml = ler_pyproject(caminho_seu_toml)
    print(declaradas_toml)

    print("\nLendo uv.lock (Versões Exatas Instaladas):")
    versoes_lock = ler_uv_lock(caminho_seu_lock)
    nome_do_projeto = obter_nome_projeto("problema-01/pyproject.toml")
    print(f"\nNome do Projeto Analisado: {nome_do_projeto}")
