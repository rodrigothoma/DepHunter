"""
Módulo de Visualização GUI dos Pacotes Desatualizados.

Responsável por renderizar a interface web via Streamlit para exibir
as dependências que possuem versões mais recentes no PyPI.
"""

import streamlit as st


def render(outdated_list: list) -> None:
    """
    Renderiza a tabela de dependências desatualizadas.

    Args:
        outdated_list (list): Lista de dicionários contendo informações
                              dos pacotes desatualizados gerada pelo motor.
    """
    st.subheader("⚠️ Análise de Dependências Desatualizadas")
    st.write(
        "Pacotes do seu projeto que possuem versões mais recentes disponíveis no PyPI."
    )

    if not outdated_list:
        st.success("✅ Parabéns! Todas as dependências estão atualizadas.")
        return

    # Separa os dados em categorias para ficar bonito na tela
    desatualizados = [r for r in outdated_list if r.get("status") != "not_found"]
    nao_encontrados = [r for r in outdated_list if r.get("status") == "not_found"]

    if desatualizados:
        st.dataframe(desatualizados, use_container_width=True)

    if nao_encontrados:
        st.warning(
            f"Não foi possível encontrar {len(nao_encontrados)} pacote(s) no PyPI para verificação."
        )
