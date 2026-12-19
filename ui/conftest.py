import pytest
from playwright.sync_api import Page

from pages.pages import MainPage


@pytest.fixture
def main_page(page: Page):
    return MainPage(page)


