"""
Module responsible for rendering the Ghost Dependencies view.
"""

import streamlit as st


def render(ghosts_dict: dict[str, list[str]]):
    """
    Renders the ghost dependencies tab in the interface.
    
    Args:
        ghosts_dict (dict): Dictionary in the format { "package_name": ["file1.py", "file2.py"] }
    """
    st.subheader("👻 Dependências Fantasmas")
    st.markdown(
        "Pacotes que estão sendo **importados e usados no código**, "
        "mas **NÃO foram declarados** nos arquivos de configuração (ex: `pyproject.toml` ou `requirements.txt`)."
    )
    st.divider() 

    if not ghosts_dict:
        st.success("✅ Excelente! Nenhuma dependência fantasma foi encontrada no seu projeto. Todos os imports estão corretamente declarados.")
        return 

    st.error(f"🚨 Atenção: Foram encontrados **{len(ghosts_dict)}** pacotes fantasmas que podem quebrar o projeto em outras máquinas!")

    for ghost_package, files_list in ghosts_dict.items():
        with st.expander(f"📦 {ghost_package}"):
            st.markdown("**Arquivos onde este pacote foi importado:**")
            
            for file_path in files_list:
                st.code(file_path, language="text")