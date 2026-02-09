import pytest

from tests.async_helpers import (
    ADD_BACKPACK,
    CART_LINK,
    CHECKOUT_BUTTON,
    CONTINUE_BUTTON,
    FIRST_NAME,
    LAST_NAME,
    PASSWORD,
    POSTAL_CODE,
    STANDARD_USER,
    get_error_message,
    login,
    new_page,
)


@pytest.mark.asyncio
async def test_async_checkout_missing_postal_code():
    async with new_page() as page:
        await login(page, STANDARD_USER, PASSWORD)
        await page.click(ADD_BACKPACK)
        await page.click(CART_LINK)
        await page.click(CHECKOUT_BUTTON)
        await page.fill(FIRST_NAME, "Test")
        await page.fill(LAST_NAME, "User")
        await page.fill(POSTAL_CODE, "")
        await page.click(CONTINUE_BUTTON)
        assert "Postal Code is required" in await get_error_message(page)
