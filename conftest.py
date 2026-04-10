import pytest
from playwright.sync_api import sync_playwright

BASE_URL = "https://www.saucedemo.com/"

@pytest.fixture(scope="function")
def page():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()
        page.goto(BASE_URL, timeout=60000)
        page.wait_for_load_state("load")
        yield page
        browser.close()