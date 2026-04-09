"""
Integration tests for the Outdated Dependencies View.
Uses fake project data to test the real flow, following the team's pattern.
"""
import unittest

# Importa a sua tela
from dephunter.views.outdate_view import show_outdate_view 

class TestOutdateView(unittest.TestCase):
    
    def test_view_with_fake_project_data(self):
        """Tests the view using fake dependency data, without mocks."""
        
        # 1. O "Projeto Fake" (dados de teste)
        # Simulamos o que o import_parser entregaria
        fake_dependencies = {
            "requests": "2.20.0",
            "pandas": "Unknown" # Incluímos um 'Unknown' para garantir que não quebra
        }
        
        # 2. Executando a tela de verdade
        try:
            show_outdate_view(fake_dependencies)
            test_success = True
        except Exception as e:
            print(f"Error rendering view: {e}")
            test_success = False
            
        # 3. Verificando se rodou até o final sem "explodir" a tela
        self.assertTrue(test_success, "A view falhou ao processar o projeto fake.")

if __name__ == "__main__":
    unittest.main()