"""
Integration tests for the Outdated Dependencies View.
Uses fake project data to test the real flow, following the team's pattern.
"""
import unittest

from dephunter.views.outdate_view import show_outdate_view

class TestOutdateView(unittest.TestCase):
    
    def test_view_with_fake_project_data(self):
        """Tests the view using fake dependency data, without mocks."""
        
        # 1. Fake project data
        # Simulating the output from import_parser
        fake_dependencies = {
            "requests": "2.20.0",
            "pandas": "Unknown" # Including 'Unknown' to ensure resilience
        }
        
        # 2. Rendering the view
        try:
            show_outdate_view(fake_dependencies)
            test_success = True
        except Exception as e:
            print(f"Error rendering view: {e}")
            test_success = False
            
        # 3. Verify if the view runs without crashing
        self.assertTrue(test_success, "The view failed to process the fake project data.")

if __name__ == "__main__":
    unittest.main()