"""
Test module for the Zombie View UI component.

Uses Streamlit's native AppTest framework to verify UI rendering without a browser.
It ensures the component behaves correctly based on the injected properties.
"""

from streamlit.testing.v1 import AppTest

def test_render_with_no_zombies() -> None:
    """
    Test the UI behavior when a clean project (0 zombies) is analyzed.
    Expects a metric of '0' and a success message.
    """

    def app_not_infected():
        from gui.zombie_view import render
        render([])

    at = AppTest.from_function(app_not_infected)

    at.run()

    assert not at.exception

    assert len(at.metric) == 1
    assert at.metric[0].value == "0"

    assert len(at.success) == 1
    assert "No zombie packages found!" in at.success[0].value


def test_render_with_zombies() -> None:
    """
    Test the UI behavior when the project contains zombie dependencies.
    Expects an accurate metric counter and a warning message with the package names.
    """

    def app_with_zombies():
        from gui.zombie_view import render
        render(["requests", "flask"])

    at = AppTest.from_function(app_with_zombies)

    at.run()

    assert not at.exception

    assert at.metric[0].value == "2"

    assert len(at.warning) == 1
    assert "package(s) can be safely removed" in at.warning[0].value

    rendered_text = " ".join([md.value for md in at.markdown])
    assert "requests" in rendered_text
    assert "flask" in rendered_text