import pytest

from tests.async_helpers import (
    LOCKED_OUT_USER,
    PASSWORD,
    STANDARD_USER,
    get_error_message,
    login,
    new_page,
)


@pytest.mark.asyncio
async def test_async_valid_login():
    async with new_page() as page:
        await login(page, STANDARD_USER, PASSWORD)
        assert await page.locator(".inventory_item").count() > 0


@pytest.mark.asyncio
async def test_async_locked_out_user_login():
    async with new_page() as page:
        await login(page, LOCKED_OUT_USER, PASSWORD)
        assert "Epic sadface" in await get_error_message(page)


@pytest.mark.asyncio
async def test_async_login_missing_username():
    async with new_page() as page:
        await login(page, "", PASSWORD)
        assert "Username is required" in await get_error_message(page)


@pytest.mark.asyncio
async def test_async_login_missing_password():
    async with new_page() as page:
        await login(page, STANDARD_USER, "")
        assert "Password is required" in await get_error_message(page)
