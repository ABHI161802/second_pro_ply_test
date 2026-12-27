import pytest
from pages.login_page import LoginPage


@pytest.mark.ui
def test_login_rejects_invalid_credentials(page, base_url):
    login = LoginPage(page, base_url)
    login.open("/login")
    login.login("invalid-user@example.com", "WrongPassword123!")
    login.verify_login_error()
