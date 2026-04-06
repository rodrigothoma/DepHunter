"""
Módulo de Visualização GUI dos Pacotes Zumbis.

É responsável por fornecer a interface web via Streamlit, recebendo o upload
do projeto (.zip) e orquestrando as chamadas para as pipelines de Ingestion,
Parsing e Analysis do DepHunter.
"""

import streamlit as st
import sys
import os
import tempfile
from pathlib import Path

# Garante que o Streamlit enxergue a raiz do projeto, o problema-01 ao invés de
# ficar isolado na pasta 'gui', prevenindo erros de ModuleNotFoundError.
caminho_raiz = str(Path(__file__).parent.parent.resolve())
if caminho_raiz not in sys.path:
    sys.path.insert(0, caminho_raiz)

from dephunter.analysis.zombie_analyzer import analyze_zombies
from dephunter.ingestion.ingestion_pipeline import run_ingestion
from dephunter.parsing.parsing_pipeline import run_parsing

def render_zombies(zombies_list: list[str]) -> None:
    """
    Renderiza os componentes visuais dos pacotes zumbis na interface.

    Args:
        zombies_list (list[str]): Lista com o nome das dependências que foram
                                  declaradas, mas não utilizadas no código.
    """
    st.subheader("Pacotes Zumbis")
    st.write("Dependências declaradas nos arquivos de configuração, mas não utilizadas no código fonte.")

    total_zombies = len(zombies_list)
    st.metric(label="Total Encontrado", value=total_zombies)

    if total_zombies == 0:
        st.success("Nenhum pacote zumbi foi encontrado neste projeto.")
    else:
        st.warning("Os seguintes pacotes estão consumindo espaço à toa e podem ser removidos:")
        for zumbi in zombies_list:
            st.markdown(f"- `{zumbi}`")

if __name__ == "__main__":
    st.title("DepHunter - Análise De Dependências Zumbis")
    st.write("Faça o upload do projeto para buscar dependências zumbis.")

    arquivo_projeto = st.file_uploader("Selecione o projeto (.zip)", type=["zip"])

    if arquivo_projeto is not None:

        with st.spinner("Descompactando e analisando os arquivos..."):

            # O Streamlit armazena o upload apenas na memória RAM.
            # Criamos um arquivo temporário no disco físico pois a pipeline de ingestão
            # exige um caminho real (path) para conseguir descompactar o .zip.
            with tempfile.NamedTemporaryFile(delete=False, suffix=".zip") as tmp_zip:
                tmp_zip.write(arquivo_projeto.getvalue())
                caminho_zip_temporario = tmp_zip.name

            try:
                # 1. Ingestion: Descompacta e filtra o que é código útil
                arquivos_importantes = run_ingestion(caminho_zip_temporario)

                # 2. Parsing: Lê as bibliotecas de dentro dos arquivos e do pyproject
                dados_parseados = run_parsing(arquivos_importantes)

                declaradas_reais = dados_parseados["declared_deps"]
                usadas_reais = dados_parseados["raw_imports"]

                # 3. Analysis: Cruza as listas para achar a diferença
                zumbis_encontrados = analyze_zombies(declaradas_reais, usadas_reais)

            except Exception as erro:
                st.error(f"Ocorreu um erro durante o processamento: {erro}")
                zumbis_encontrados = []

            finally:
                # Isso garante que o .zip será apagado do HD do
                # usuário mesmo se ocorrer uma falha crítica na análise.
                if os.path.exists(caminho_zip_temporario):
                    os.remove(caminho_zip_temporario)

        st.divider()
        if 'zumbis_encontrados' in locals():
            render_zombies(zumbis_encontrados)