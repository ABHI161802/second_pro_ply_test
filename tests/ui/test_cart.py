import pytest
from pages.home_page import HomePage
from pages.product_page import ProductPage


@pytest.mark.ui
def test_add_product_to_cart(page, base_url):
    home = HomePage(page, base_url)
    home.open("/")
    home.search("computer")

    # Select the first matching product result and open its details.
    first_product = page.locator(".product-item").first
    first_product.locator("h2 a").click()

    product = ProductPage(page, base_url)
    product.add_to_cart()
    product.verify_cart_has_item()
