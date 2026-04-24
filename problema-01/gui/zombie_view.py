"""
Módulo de Visualização GUI dos Pacotes Zumbis.
"""

import streamlit as st

def render(zombies_list: list[dict]) -> None:
    """
    Renderiza a aba de Dependências Zumbis com os metadados enriquecidos (Tamanho e Data).
    
    Args:
        zombies_list: lista de dicionários contendo 'package', 'upload_date' e 'size_bytes'.
    """
    total = len(zombies_list)

    col1, col2 = st.columns([1, 3])
    with col1:
        st.metric(label="🧟 Zombies Encontrados", value=total)
    with col2:
        st.markdown(
            """
        <div class="info-card">
            <div class="info-card-label">O que são Zombies?</div>
            <div class="info-card-text">Declarados nos ficheiros de configuração, mas <strong class="red">nunca importados</strong> no código-fonte.</div>
        </div>
        """,
            unsafe_allow_html=True,
        )

    st.divider()

    if total == 0:
        st.success("✅ Nenhum pacote zombie encontrado!")
        return

    st.warning(f"⚠️ {total} pacote(s) podem ser removidos com segurança:")
    
    cols = st.columns(3)
    for i, zombie in enumerate(zombies_list):
        pkg_name = zombie.get("package", "desconhecido")
        
        # Formatação de data e tamanho (convertendo bytes para KB)
        raw_date = zombie.get("upload_date", "N/A")
        date_str = raw_date[:10] if raw_date != "N/A" else "N/A"
        size_kb = zombie.get("size_bytes", 0) / 1024

        with cols[i % 3]:
            st.markdown(
                f"""
            <div class="zombie-tag" style="padding: 12px; border: 1px solid #334155; border-radius: 8px; margin-bottom: 10px; background-color: #1e293b;">
                <div style="font-size: 1.1rem; font-weight: bold; margin-bottom: 5px;">🧟 <code>{pkg_name}</code></div>
                <div style="font-size: 0.85rem; color: #94a3b8;">📅 Lançamento: {date_str}</div>
                <div style="font-size: 0.85rem; color: #94a3b8;">📦 Tamanho: {size_kb:.2f} KB</div>
            </div>
            """,
                unsafe_allow_html=True,
            )