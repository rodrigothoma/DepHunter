"""
Módulo responsável pela renderização da visualização de Dependências Fantasmas (Ghost).
"""

import streamlit as st

def render(ghosts_list: list[dict]) -> None:
    """
    Renderiza a aba de Dependências Fantasmas com pacotes, metadados e caminhos de ficheiros.
    
    Args:
        ghosts_list: lista de dicionários contendo 'package', 'files', 'upload_date' e 'size_bytes'.
    """
    total = len(ghosts_list)

    col1, col2 = st.columns([1, 3])
    with col1:
        st.markdown(
            f"""
        <div class="info-card" style="text-align:center">
            <div class="info-card-label">
                <i class="fa-solid fa-ghost"></i> Fantasmas Encontrados
            </div>
            <div style="font-size:2.5rem;font-weight:700;color:#e2e8f0">{total}</div>
        </div>
        """,
            unsafe_allow_html=True,
        )
    with col2:
        st.markdown(
            """
        <div class="info-card">
            <div class="info-card-label">O que são Fantasmas?</div>
            <div class="info-card-text">Pacotes <strong class="purple">importados no código</strong>, mas não declarados nos ficheiros de configuração.</div>
        </div>
        """,
            unsafe_allow_html=True,
        )

    st.divider()

    if not ghosts_list:
        st.success("✅ Nenhuma dependência fantasma encontrada!")
        return

    st.error(f"🚨 {total} pacote(s) fantasma detectado(s)!")

    for ghost in ghosts_list:
        pkg_name = ghost.get("package", "desconhecido")
        files = ghost.get("files", [])
        
        # Formatação de metadados
        raw_date = ghost.get("upload_date", "N/A")
        date_str = raw_date[:10] if raw_date != "N/A" else "N/A"
        size_kb = ghost.get("size_bytes", 0) / 1024

        # Título enriquecido para o componente de expansão (conforme US06)
        expander_title = f"📦 {pkg_name} — {len(files)} ficheiro(s) | 📅 {date_str} | 📏 {size_kb:.2f} KB"
        
        with st.expander(expander_title):
            st.info(f"**Dados do PyPI:** Última versão lançada em {date_str} com aproximadamente {size_kb:.2f} KB.")
            st.write("**Onde este pacote foi importado:**")
            for f in files:
                st.markdown(
                    f'<div class="ghost-filepath">📄 {f}</div>', unsafe_allow_html=True
                )