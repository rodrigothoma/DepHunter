"""
Módulo de Visualização GUI dos Pacotes Zumbis.
"""

import streamlit as st


def render(zombies_list: list[str]) -> None:
    st.subheader("🧟 Pacotes Zumbis")
    st.write(
        "Dependências declaradas nos arquivos de configuração, mas **não utilizadas** no código fonte."
    )

    total_zombies = len(zombies_list)
    st.metric(label="Total Encontrado", value=total_zombies)

    if total_zombies == 0:
        st.success("✅ Nenhum pacote zumbi foi encontrado! Seu projeto está limpo.")
    else:
        st.warning(
            "Os seguintes pacotes estão consumindo espaço à toa e podem ser removidos do seu requirements.txt:"
        )
        # CORREÇÃO AQUI: zumbi é apenas uma string, então imprimimos direto!
        for zumbi in zombies_list:
            st.markdown(f"- 📦 `{zumbi}`")
