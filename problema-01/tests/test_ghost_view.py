"""
Test module for the Ghost Dependencies view using Streamlit AppTest.

This module ensures that the UI components (success messages, warnings, 
and expandable lists) are rendered correctly based on the presence or 
absence of ghost dependencies.
"""

from streamlit.testing.v1 import AppTest

def test_render_clean_project_apptest() -> None:
    """
    Tests the rendering of the ghost view when no ghost dependencies exist.

    It simulates a Streamlit application execution with an empty dataset
    and verifies that the success UI is displayed properly.
    """
    def app_limpo() -> None:
        from gui.ghost_view import render 
        
        # Tipagem explícita para o dicionário vazio
        empty_ghosts: dict[str, list[str]] = {}
        render(empty_ghosts)

    at = AppTest.from_function(app_limpo)
    at.run()
    
    assert not at.exception 
    assert len(at.success) == 1 
    assert "Excelente! Nenhuma dependência fantasma" in at.success[0].value


def test_render_with_ghosts_apptest() -> None:
    """
    Tests the rendering of the ghost view when ghost dependencies are detected.

    It simulates a Streamlit application with mock data containing undeclared
    packages and verifies if the correct error warnings and expanders are drawn.
    """
    def app_com_fantasmas() -> None:
        from gui.ghost_view import render
        
        # Tipagem explícita para o dicionário com dados
        ghosts_data: dict[str, list[str]] = {
            "requests": ["src/api.py"],
            "pandas": ["src/data.py", "src/process.py"]
        }
        render(ghosts_data)

    at = AppTest.from_function(app_com_fantasmas)
    at.run()

    assert not at.exception
    assert len(at.error) == 1
    assert "Atenção: Foram encontrados" in at.error[0].value
    
    assert len(at.expander) == 2
    assert at.expander[0].label == "📦 requests"
    assert at.expander[1].label == "📦 pandas"