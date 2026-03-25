import ast


def extrair_imports(caminho_arquivo):
    """
    Lê um arquivo Python e usa a Árvore Sintática Abstrata (AST)
    para extrair apenas os imports reais, ignorando comentários e strings.
    """
    lista_imports = set()  # Usamos 'set' para não ter imports duplicados!

    try:
        # 1. Lê o código inteiro como uma grande string
        with open(caminho_arquivo, "r", encoding="utf-8") as arquivo:
            codigo_fonte = arquivo.read()

        # 2. Transforma o texto em uma Árvore Sintática (A mágica do AST)
        arvore = ast.parse(codigo_fonte)

        # 3. Caminha pelos "galhos" da árvore procurando os nós de Import
        for no in ast.walk(arvore):

            # Se for um "import modulo"
            if isinstance(no, ast.Import):
                for alias in no.names:
                    # Pega apenas o pacote principal (ex: 'pandas.DataFrame' vira 'pandas')
                    pacote_principal = alias.name.split(".")[0]
                    lista_imports.add(pacote_principal)

            # Se for um "from modulo import funcao"
            elif isinstance(no, ast.ImportFrom):
                if no.module:  # Garante que não é um import relativo vazio
                    pacote_principal = no.module.split(".")[0]
                    lista_imports.add(pacote_principal)

    except SyntaxError:
        print(
            f"Aviso: Erro de sintaxe no arquivo {caminho_arquivo}. Ele será ignorado."
        )
    except Exception as e:
        print(f"Erro ao ler {caminho_arquivo}: {e}")

    # Retorna os dados organizados (convertendo o set de volta para lista)
    return {"arquivo": caminho_arquivo, "imports": list(lista_imports)}


# BLOCO DE TESTE
if __name__ == "__main__":
    # Teste rápido criando um arquivo falso
    caminho_teste = "teste_ast.py"
    with open(caminho_teste, "w", encoding="utf-8") as f:
        f.write(
            "import os\nfrom datetime import datetime\n# import requests (isso deve ser ignorado!)\n"
        )

    print(extrair_imports(caminho_teste))
