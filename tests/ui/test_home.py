import pytest
from pages.home_page import HomePage


@pytest.mark.ui
def test_home_page_loads(page, base_url):
    home = HomePage(page, base_url)
    home.open("/")
    home.verify_home_page()


@pytest.mark.ui
def test_home_search_returns_products(page, base_url):
    home = HomePage(page, base_url)
    home.open("/")
    home.search("computer")
    assert "search" in page.url.lower()
    assert page.locator(".product-item").count() > 0
