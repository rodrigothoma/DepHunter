"""
Integration tests for the Outdated Dependencies View component.

Covers the main rendering scenarios: outdated packages, empty results,
unresolvable packages, and mixed status data.
"""

from unittest.mock import MagicMock, patch
from gui.outdated_view import render


@patch("gui.outdated_view.st")
def test_render_with_outdated_dependencies(mock_st):
    """
    Verify that a list of outdated packages triggers markdown renders
    and suppresses warning and success messages.
    """
    mock_st.columns.return_value = (MagicMock(), MagicMock())

    data = [
        {
            "package": "requests",
            "current_version": "2.20.0",
            "latest_version": "2.31.0",
            "upload_date": "2023-05-22",
            "status": "outdated",
        }
    ]

    render(data)

    mock_st.columns.assert_called_once()
    mock_st.divider.assert_called_once()

    assert mock_st.markdown.called

    mock_st.success.assert_not_called()
    mock_st.expander.assert_not_called()


@patch("gui.outdated_view.st")
def test_render_empty_list(mock_st):
    """
    Verify that an empty dependency list triggers a success message
    and skips the tags entirely.
    """
    mock_st.columns.return_value = (MagicMock(), MagicMock())

    render([])

    mock_st.columns.assert_called_once()
    mock_st.divider.assert_called_once()

    mock_st.success.assert_called_once()
    mock_st.expander.assert_not_called()


@patch("gui.outdated_view.st")
def test_render_only_not_found(mock_st):
    """
    Verify that packages absent from the registry produce an expander
    without rendering a success message.
    """
    mock_st.columns.return_value = (MagicMock(), MagicMock())

    data = [{"package": "unknown-lib", "status": "not_found"}]

    render(data)

    mock_st.columns.assert_called_once()
    mock_st.divider.assert_called_once()

    mock_st.expander.assert_called_once()
    mock_st.success.assert_not_called()


@patch("gui.outdated_view.st")
def test_render_mixed_data(mock_st):
    """
    Verify that a payload containing both outdated and unresolvable
    packages renders the markdown tags and the expander simultaneously.
    """
    mock_st.columns.return_value = (MagicMock(), MagicMock())

    data = [
        {
            "package": "requests",
            "current_version": "2.20.0",
            "latest_version": "2.31.0",
            "status": "outdated",
        },
        {"package": "fake-lib", "status": "not_found"},
    ]

    render(data)

    mock_st.columns.assert_called_once()
    assert mock_st.markdown.called

    mock_st.expander.assert_called_once()
    mock_st.success.assert_not_called()
