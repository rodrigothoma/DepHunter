"""
Test module for the Zombie View UI component.

Uses unittest.mock to verify UI rendering logic and ensure
the component behaves correctly with the enriched metadata structure
(package, upload_date, size_bytes).
"""

from unittest.mock import MagicMock, patch
from gui.zombie_view import render


@patch("gui.zombie_view.st")
def test_render_with_no_zombies(mock_st) -> None:
    """
    Test the UI behavior when a clean project (0 zombies) is analyzed.
    Expects the English label and a success message with no warning.
    """
    mock_st.columns.return_value = [MagicMock(), MagicMock()]

    render([])

    mock_st.metric.assert_called_once_with(label="🧟 Zombies Found", value=0)
    mock_st.success.assert_called_once()
    mock_st.warning.assert_not_called()


@patch("gui.zombie_view.st")
def test_render_with_zombies(mock_st) -> None:
    """
    Test the UI behavior when zombie dependencies are found.
    Expects a warning, the correct count, and at least one markdown card per package.
    """
    mock_st.columns.side_effect = [
        [MagicMock(), MagicMock()],  # info row (metric + description)
        [MagicMock(), MagicMock(), MagicMock()],  # card grid (3 columns)
    ]

    payload = [
        {
            "package": "requests",
            "upload_date": "2024-01-01T12:00:00",
            "size_bytes": 10240,
        },
        {
            "package": "flask",
            "upload_date": "N/A",
            "size_bytes": 0,
        },
    ]

    render(payload)

    mock_st.metric.assert_called_once_with(label="🧟 Zombies Found", value=2)
    mock_st.warning.assert_called_once()
    assert mock_st.markdown.call_count >= 3
    mock_st.success.assert_not_called()
