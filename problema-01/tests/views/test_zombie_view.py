"""
Test module for the Zombie View UI component.

Uses unittest.mock to verify UI rendering logic and ensure
the component behaves correctly based on the injected properties.
"""

from unittest.mock import MagicMock, patch
from gui.zombie_view import render


@patch("gui.zombie_view.st")
def test_render_with_no_zombies(mock_st) -> None:
    mock_st.columns.return_value = [MagicMock(), MagicMock()]

    render([])

    assert mock_st.markdown.call_count >= 2
    mock_st.success.assert_called_once()
    mock_st.warning.assert_not_called()


@patch("gui.zombie_view.st")
def test_render_with_zombies(mock_st) -> None:
    mock_st.columns.side_effect = [
        [MagicMock(), MagicMock()],
        [MagicMock(), MagicMock(), MagicMock()],
    ]

    render(["requests", "flask"])

    assert mock_st.markdown.call_count >= 4
    mock_st.warning.assert_called_once()
    mock_st.success.assert_not_called()
