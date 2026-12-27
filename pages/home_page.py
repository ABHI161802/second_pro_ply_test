from playwright.sync_api import Page, expect
from pages.base_page import BasePage


class HomePage(BasePage):
    def __init__(self, page: Page, base_url: str):
        super().__init__(page, base_url)
        self.logo = page.locator(".header-logo")
        self.search_box = page.locator("#small-searchterms")
        self.search_button = page.locator("input.button-1.search-box-button")

    def verify_home_page(self):
        expect(self.page).to_have_title("Demo Web Shop")
        expect(self.logo).to_be_visible()

    def search(self, text: str):
        self.search_box.fill(text)
        self.search_button.click()
