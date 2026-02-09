import pytest
from playwright.async_api import expect

from tests.async_helpers import PASSWORD, STANDARD_USER, login, new_page


@pytest.mark.asyncio
async def test_async_login_has_username_password_fields():
    async with new_page() as page:
        await page.goto("/")
        await expect(page.locator("[data-test='username']")).to_be_visible()
        await expect(page.locator("[data-test='password']")).to_be_visible()


@pytest.mark.asyncio
async def test_async_inventory_has_cart_link():
    async with new_page() as page:
        await login(page, STANDARD_USER, PASSWORD)
        await expect(page.locator(".shopping_cart_link")).to_be_visible()
