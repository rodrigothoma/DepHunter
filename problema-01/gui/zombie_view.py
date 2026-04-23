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
from typing import Optional

# Por conta do Streamlit executar scripts em um contexto isolado
# foi injetado a raiz do projeto no sys.path para garantir que o interpretador
# encontre os pacotes internos (dephunter) sem dar erro.
root_path = str(Path(__file__).parent.parent.resolve())
if root_path not in sys.path:
    sys.path.insert(0, root_path)

from dephunter.analysis.zombie_analyzer import analyze_zombies
from dephunter.ingestion.ingestion_pipeline import run_ingestion
from dephunter.parsing.parsing_pipeline import run_parsing


# 1. VIEW
def page_setup() -> None:
    """Configura metadados da aba do navegador e o layout estrutural da página."""
    st.set_page_config(
        page_title="DepHunter | Zombies", page_icon="🧟", layout="centered"
    )


def render(zombies_list: list[str]) -> None:
    """
    Renderiza os componentes visuais de alerta e as métricas na interface.

    Args:
        zombies_list (list[str]): Lista de pacotes identificados como não utilizados.
    """
    st.subheader("Zombie Packages")
    st.write(
        "Dependencies declared in configuration files, but not used in the source code."
    )

    total_zombies = len(zombies_list)
    st.metric(label="Total Found", value=total_zombies)

    if total_zombies == 0:
        st.success("No zombie packages found in this project.")
    else:
        st.warning(
            "The following packages are consuming unnecessary space and can be removed:"
        )
        for zombie in zombies_list:
            st.markdown(f"- `{zombie}`")


# 2. CONTROLLER
def process_zip_file(byte_stream_file) -> Optional[list[str]]:
    """
    Orquestra o fluxo de processamento de um projeto compactado.

    Transfere o arquivo da memória RAM para o disco físico, aciona as pipelines
    do sistema e garante a limpeza dos recursos do sistema operacional ao final.

    Args:
        byte_stream_file: Objeto de arquivo carregado via interface (mantido em memória).

    Returns:
        Optional[list[str]]: Lista de dependências zumbis, ou None em caso de falha crítica.
    """
    zombies_found = None

    # O file_uploader do Streamlit mantém o arquivo retido na memória RAM.
    # Criamos um arquivo físico temporário pois a pipeline de ingestão
    # requer um caminho de sistema real (path) para conseguir realizar a extração.
    with tempfile.NamedTemporaryFile(delete=False, suffix=".zip") as tmp_zip:
        tmp_zip.write(byte_stream_file.getvalue())
        temporary_zip_path = tmp_zip.name

    try:
        important_files = run_ingestion(temporary_zip_path)
        parsed_data = run_parsing(important_files)

        actual_declared = parsed_data["declared_deps"]
        actual_used = parsed_data["raw_imports"]

        zombies_found = analyze_zombies(actual_declared, actual_used)

    except Exception as error:
        # Intercepta erros para evitar que a aplicação "quebre" (crash) exibindo
        # a stack trace no navegador do usuário final.
        st.error(f"An error occurred during processing: {error}")

    finally:
        # Bloco de segurança crítico. Garante que o arquivo temporário será apagado
        # do disco rígido independentemente de a análise ter falhado ou tido sucesso.
        if os.path.exists(temporary_zip_path):
            os.remove(temporary_zip_path)

    return zombies_found


# 3. MAIN
def main() -> None:
    """Ponto de entrada da aplicação. Gerencia o estado da tela e eventos do usuário."""
    page_setup()

    st.title("DepHunter - Zombie Hunter")
    st.write("Upload your project to find unused dependencies.")

    project_file = st.file_uploader("Select the project (.zip)", type=["zip"])

    if project_file is not None:
        with st.spinner("Extracting and analyzing files..."):
            results = process_zip_file(project_file)

        # Só vai desenhar a tabela de resultados na tela se o Controller
        # conseguiu concluir o processamento sem retornar None.
        if results is not None:
            st.divider()
            render(results)


if __name__ == "__main__":
    main()
