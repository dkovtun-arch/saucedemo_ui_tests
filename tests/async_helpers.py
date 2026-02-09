import os
from contextlib import asynccontextmanager

from playwright.async_api import Page, async_playwright

from config.config import BASE_URL, DEFAULT_TIMEOUT

STANDARD_USER = "standard_user"
LOCKED_OUT_USER = "locked_out_user"
PASSWORD = "secret_sauce"

USERNAME_INPUT = "[data-test='username']"
PASSWORD_INPUT = "[data-test='password']"
LOGIN_BUTTON = "[data-test='login-button']"
ERROR_MESSAGE = "[data-test='error']"

INVENTORY_ITEMS = ".inventory_item"
INVENTORY_ITEM_NAME = ".inventory_item_name"
INVENTORY_ITEM_PRICE = ".inventory_item_price"
INVENTORY_ITEM_LINK = ".inventory_item_name a, .inventory_item_name"

CART_BADGE = ".shopping_cart_badge"
CART_LINK = ".shopping_cart_link"
ADD_BACKPACK = "[data-test='add-to-cart-sauce-labs-backpack']"
ADD_BIKE_LIGHT = "[data-test='add-to-cart-sauce-labs-bike-light']"
SORT_DROPDOWN = ".product_sort_container, [data-test='product_sort_container']"

CHECKOUT_BUTTON = "[data-test='checkout']"
FIRST_NAME = "[data-test='firstName']"
LAST_NAME = "[data-test='lastName']"
POSTAL_CODE = "[data-test='postalCode']"
CONTINUE_BUTTON = "[data-test='continue']"

DETAILS_NAME = ".inventory_details_name"
DETAILS_PRICE = ".inventory_details_price"
BACK_TO_PRODUCTS = "[data-test='back-to-products']"


def _is_headless() -> bool:
    value = os.getenv("HEADLESS", "true").strip().lower()
    return value in {"1", "true", "yes"}


@asynccontextmanager
async def new_page():
    async with async_playwright() as playwright:
        browser = await playwright.chromium.launch(headless=_is_headless())
        context = await browser.new_context(base_url=BASE_URL)
        page = await context.new_page()
        page.set_default_timeout(DEFAULT_TIMEOUT)
        try:
            yield page
        finally:
            await context.close()
            await browser.close()


async def login(page: Page, username: str, password: str) -> None:
    await page.goto("/")
    await page.fill(USERNAME_INPUT, username)
    await page.fill(PASSWORD_INPUT, password)
    await page.click(LOGIN_BUTTON)


async def get_error_message(page: Page) -> str:
    return await page.locator(ERROR_MESSAGE).inner_text()


async def get_prices(page: Page) -> list[float]:
    raw = await page.locator(INVENTORY_ITEM_PRICE).all_inner_texts()
    return [float(value.replace("$", "")) for value in raw]


async def get_names(page: Page) -> list[str]:
    return await page.locator(INVENTORY_ITEM_NAME).all_inner_texts()
