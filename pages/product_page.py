from playwright.sync_api import Page, expect
from pages.base_page import BasePage


class ProductPage(BasePage):
    def __init__(self, page: Page, base_url: str):
        super().__init__(page, base_url)
        self.add_to_cart_button = page.locator(
            "input[id^='add-to-cart-button-']"
        )
        self.cart_qty = page.locator(".cart-qty")

    def add_to_cart(self):
        self.add_to_cart_button.first.click()

    def verify_cart_has_item(self):
        expect(self.cart_qty).to_contain_text("1")
