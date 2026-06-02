"""
Test module for the Ghost View UI component.

Ensures that the interface correctly renders the enriched metadata
for ghost packages, including file paths, dates, and sizes (US06).
"""

from unittest.mock import MagicMock, patch
from gui.ghost_view import render


@patch("gui.ghost_view.st")
def test_render_with_no_ghosts(mock_st) -> None:
    """
    Test the UI behavior when no ghosts are found.
    """
    mock_st.columns.return_value = [MagicMock(), MagicMock()]

    render([])

    mock_st.success.assert_called_once()
    mock_st.error.assert_not_called()
    mock_st.expander.assert_not_called()


@patch("gui.ghost_view.st")
def test_render_with_ghosts(mock_st) -> None:
    """
    Test the UI behavior with enriched ghost dependencies.
    """
    mock_st.columns.return_value = [MagicMock(), MagicMock()]

    payload = [
        {
            "package": "beautifulsoup4",
            "files": ["src/api/client.py"],
            "upload_date": "2023-11-30T15:08:24",
            "size_bytes": 107721,
        }
    ]

    render(payload)

    mock_st.error.assert_called_once()
    mock_st.expander.assert_called_once()
    mock_st.info.assert_called_once()
    mock_st.write.assert_called_once_with("**Where this package is imported:**")
    assert mock_st.markdown.called
    mock_st.success.assert_not_called()
