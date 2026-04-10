"""
Integration tests for the Outdated Dependencies View component.
"""
import unittest
from gui.outdated_view import render

class TestOutdateView(unittest.TestCase):
    """
    Test suite for the outdated packages visualization.
    """

    def test_render_with_mocked_dependencies(self):
        """
        Verifies if the render function processes a standard list 
        of outdated dependencies without raising exceptions.
        """
        mock_data = [
            {
                "package": "requests", 
                "current": "2.20.0", 
                "latest": "2.31.0", 
                "status": "outdated"
            },
            {
                "package": "pandas", 
                "current": "1.0.0", 
                "latest": "2.1.0", 
                "status": "outdated"
            }
        ]
        
        execution_error = False
        try:
            render(mock_data)
        except Exception as error:
            print(f"Render Execution Error: {error}")
            execution_error = True
            
        self.assertFalse(
            execution_error, 
            "The view component failed to render the provided dependency list."
        )

if __name__ == "__main__":
    unittest.main()