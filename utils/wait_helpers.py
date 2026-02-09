from playwright.sync_api import Page


def wait_for_visible(page: Page, locator: str, timeout: int = 5000) -> None:
    page.wait_for_selector(locator, state="visible", timeout=timeout)
