"""
Test module for the Ghost Dependencies view using Streamlit AppTest.
"""

from streamlit.testing.v1 import AppTest

def test_render_clean_project_apptest():
    """Testa se o projeto limpo exibe a mensagem de sucesso na tela virtual."""
    
    def app_limpo():
        from gui.ghost_view import render 
        empty_ghosts = {}
        render(empty_ghosts)

    at = AppTest.from_function(app_limpo)
    at.run()
    
    assert not at.exception 
    assert len(at.success) == 1 
    # MUDANÇA AQUI: Procurando a frase em português!
    assert "Excelente! Nenhuma dependência fantasma" in at.success[0].value


def test_render_with_ghosts_apptest():
    """Testa se projetos com fantasmas renderizam os erros e expanders na tela virtual."""
    
    def app_com_fantasmas():
        from gui.ghost_view import render
        ghosts_data = {
            "requests": ["src/api.py"],
            "pandas": ["src/data.py", "src/process.py"]
        }
        render(ghosts_data)

    at = AppTest.from_function(app_com_fantasmas)
    at.run()

    assert not at.exception
    assert len(at.error) == 1
    # MUDANÇA AQUI: Procurando a frase em português!
    assert "Atenção: Foram encontrados" in at.error[0].value
    
    assert len(at.expander) == 2
    assert at.expander[0].label == "📦 requests"
    assert at.expander[1].label == "📦 pandas"