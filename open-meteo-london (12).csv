"""End-to-end test driving a real browser via Playwright.

Run with the Flask server already running in another terminal:

    flask --app app run --host=0.0.0.0
    pytest -m e2e

This test is skipped automatically if Playwright is not installed
(e.g. in CI runs that opt out of the browser download).
"""
import pytest

playwright_api = pytest.importorskip("playwright.sync_api")


@pytest.mark.e2e
def test_dashboard_renders_tempchart():
    with playwright_api.sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto("http://localhost:5000/")
        page.wait_for_selector("canvas#tempChart")
        assert page.title() == "London Outreach dashboard"
        browser.close()
