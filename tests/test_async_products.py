import pytest

from tests.async_helpers import (
    ADD_BACKPACK,
    ADD_BIKE_LIGHT,
    BACK_TO_PRODUCTS,
    CART_BADGE,
    DETAILS_NAME,
    DETAILS_PRICE,
    INVENTORY_ITEM_LINK,
    INVENTORY_ITEMS,
    PASSWORD,
    SORT_DROPDOWN,
    STANDARD_USER,
    get_names,
    get_prices,
    login,
    new_page,
)


@pytest.mark.asyncio
async def test_async_add_to_cart_updates_badge():
    async with new_page() as page:
        await login(page, STANDARD_USER, PASSWORD)
        await page.click(ADD_BACKPACK)
        assert await page.locator(CART_BADGE).inner_text() == "1"


@pytest.mark.asyncio
async def test_async_add_multiple_items_updates_badge():
    async with new_page() as page:
        await login(page, STANDARD_USER, PASSWORD)
        await page.click(ADD_BACKPACK)
        await page.click(ADD_BIKE_LIGHT)
        assert await page.locator(CART_BADGE).inner_text() == "2"


@pytest.mark.asyncio
async def test_async_sort_products_by_price_low_to_high():
    async with new_page() as page:
        await login(page, STANDARD_USER, PASSWORD)
        await page.locator(SORT_DROPDOWN).select_option("lohi")
        prices = await get_prices(page)
        assert prices == sorted(prices)


@pytest.mark.asyncio
async def test_async_sort_products_by_name_z_to_a():
    async with new_page() as page:
        await login(page, STANDARD_USER, PASSWORD)
        await page.locator(SORT_DROPDOWN).select_option("za")
        names = await get_names(page)
        assert names == sorted(names, reverse=True)


@pytest.mark.asyncio
async def test_async_open_product_details():
    async with new_page() as page:
        await login(page, STANDARD_USER, PASSWORD)
        await page.locator(INVENTORY_ITEM_LINK).first.click()
        assert await page.locator(DETAILS_NAME).inner_text() != ""
        assert (await page.locator(DETAILS_PRICE).inner_text()).startswith("$")
        await page.click(BACK_TO_PRODUCTS)
        assert await page.locator(INVENTORY_ITEMS).count() > 0
