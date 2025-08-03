import pytest
from playwright.sync_api import sync_playwright


# Fixture pro použití browseru
@pytest.fixture()
def page():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        context = browser.new_context(viewport={"width": 1440, "height": 900})
        page = context.new_page()
        page.goto("https://hrej.cz/")
        btn_accept = page.get_by_role("button", name="Souhlas")

        if btn_accept.is_visible():
            btn_accept.click()
        yield page
        page.close()
        browser.close()
