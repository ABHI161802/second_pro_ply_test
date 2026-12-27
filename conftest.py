import pytest
from playwright.sync_api import Page
from config.settings import BASE_URL, DEFAULT_TIMEOUT


@pytest.fixture(scope="session")
def base_url():
    return BASE_URL

@pytest.fixture(autouse=True)
def configure_page(page: Page):
    page.set_default_timeout(DEFAULT_TIMEOUT)
    page.set_default_navigation_timeout(DEFAULT_TIMEOUT)
    yield page


@pytest.fixture
def api_context(playwright):
    context = playwright.request.new_context(
        base_url=BASE_URL,
        extra_http_headers={"Accept": "text/html,application/json"}
    )
    yield context
    context.dispose()


@pytest.fixture
def sql_connection():
    """Optional SQL Server connection; skips DB tests when not configured."""
    import os
    required = ["DB_SERVER", "DB_DATABASE", "DB_USERNAME", "DB_PASSWORD"]
    if not all(os.getenv(key) for key in required):
        pytest.skip("SQL Server environment variables are not configured")
    from utils.db import get_sql_server_connection
    connection = get_sql_server_connection()
    yield connection
    connection.close()
