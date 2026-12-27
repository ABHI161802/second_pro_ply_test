from playwright.sync_api import Page, expect
from pages.base_page import BasePage


class SearchPage(BasePage):
    def __init__(self, page: Page, base_url: str):
        super().__init__(page, base_url)
        self.results = page.locator(".product-item")

    def verify_results_visible(self):
        expect(self.results.first).to_be_visible()
