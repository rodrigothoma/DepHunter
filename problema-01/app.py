"""
Interface Gráfica do DepHunter (Streamlit).

Este módulo atua como o ponto de entrada da GUI, orquestrando as diferentes
visões (views) do sistema e conectando a interface ao motor de análise.
Seguindo a Regra de Implementação 05 (Modularização).
"""

import streamlit as st
from main import rodar_dephunter
from gui import upload_view, zombie_view, ghost_view, outdated_view, export_view


def main():
    """
    Função principal que renderiza a estrutura do Streamlit.
    Divide o trabalho em abas para facilitar a visualização dos relatórios.
    """
    st.set_page_config(
        page_title="DepHunter Professional", page_icon="🛡️", layout="wide"
    )

    st.title("🛡️ DepHunter Professional")
    st.markdown("---")

    # 1. Gerenciamento de Upload (Responsabilidade do Membro 2)
    # A função render() deve retornar o caminho do arquivo zip após o upload
    uploaded_zip_path = upload_view.render()

    if uploaded_zip_path:
        # Execução do Motor de Análise (Fases 1, 2 e 3)
        with st.spinner("Analisando projeto e consultando PyPI..."):
            try:
                results = rodar_dephunter(uploaded_zip_path)

                st.success("Análise concluída com sucesso!")

                # 2. Criação das Abas de Visualização (Regra de Relatório Visual)
                tab1, tab2, tab3, tab4 = st.tabs(
                    [
                        "🧟 Dependências Zumbis",
                        "👻 Dependências Fantasmas",
                        "⏳ Versões Desatualizadas",
                        "💾 Exportar Relatórios",
                    ]
                )

                # Renderização das visões específicas (Membros 3, 4, 5 e 6)
                with tab1:
                    zombie_view.render(results["zombies"])

                with tab2:
                    ghost_view.render(results["ghosts"])

                with tab3:
                    outdated_view.render(results["outdated"])

                with tab4:
                    export_view.render(results)

            except Exception as e:
                st.error(f"Erro durante a análise: {e}")


if __name__ == "__main__":
    main()
