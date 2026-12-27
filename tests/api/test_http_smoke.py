import pytest


@pytest.mark.api
@pytest.mark.parametrize(
    "path",
    ["/", "/login", "/register", "/search"],
)
def test_website_pages_respond_successfully(api_context, path):
    response = api_context.get(path)
    assert response.status < 500, (
        f"{path} returned unexpected server error: {response.status}"
    )
    assert response.status in (200, 301, 302, 400), (
        f"Unexpected HTTP status for {path}: {response.status}"
    )


@pytest.mark.api
def test_homepage_response_contains_demo_web_shop(api_context):
    response = api_context.get("/")
    assert response.ok
    body = response.text()
    assert "Demo Web Shop" in body
