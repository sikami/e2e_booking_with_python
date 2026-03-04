import pytest
from playwright.sync_api import sync_playwright, APIRequestContext


@pytest.fixture(scope="session")
def api_request_context() -> APIRequestContext:
    """Provide an APIRequestContext for making HTTP requests."""
    with sync_playwright() as playwright:
        request_context = playwright.request.new_context()
        yield request_context
        request_context.dispose()
