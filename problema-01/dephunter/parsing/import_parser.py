def extrair_imports(caminho_arquivo):
    lista_imports = []

    # abre o arquivo para leitura
    with open(caminho_arquivo, "r", encoding="utf-8") as arquivo:
        
        # percorre cada linha do arquivo
        for linha in arquivo:
            linha = linha.strip()  # remove espaços e quebras de linha

            # ignora linhas vazias e comentários
            if not linha or linha.startswith("#"):
                continue

            # verifica se é um import simples
            if linha.startswith("import"):
                partes = linha.split()
                if len(partes) > 1:
                    lista_imports.append(partes[1])

            # verifica se é um import com from
            elif linha.startswith("from"):
                partes = linha.split()
                if len(partes) > 1:
                    lista_imports.append(partes[1])

    # retorna os dados organizados
    return {
        "arquivo": caminho_arquivo,
        "imports": lista_imports
    }