from playwright.sync_api import Page, expect
from pages.base_page import BasePage


class LoginPage(BasePage):
    def __init__(self, page: Page, base_url: str):
        super().__init__(page, base_url)
        self.email = page.locator("#Email")
        self.password = page.locator("#Password")
        self.login_button = page.locator("input.login-button")
        self.validation_summary = page.locator(".validation-summary-errors")

    def login(self, email: str, password: str):
        self.email.fill(email)
        self.password.fill(password)
        self.login_button.click()

    def verify_login_error(self):
        expect(self.validation_summary).to_be_visible()
