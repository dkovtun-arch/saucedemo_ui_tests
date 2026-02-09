import json
import os
from pathlib import Path

import pytest

from config.config import BASE_URL, DEFAULT_TIMEOUT
from pages.cart_page import CartPage
from pages.login_page import LoginPage
from pages.product_details_page import ProductDetailsPage
from pages.products_page import ProductsPage
from utils.data_generator import generate_checkout_data
from utils.logger import configure_logging, flush_logs, reset_logs


def _load_users() -> dict:
    data_path = Path(__file__).resolve().parents[1] / "test_data" / "users.json"
    with data_path.open(encoding="utf-8") as file:
        return json.load(file)


@pytest.fixture(scope="session")
def users() -> dict:
    return _load_users()


@pytest.fixture(scope="session")
def base_url() -> str:
    return BASE_URL


@pytest.fixture(scope="session")
def standard_user(users: dict) -> dict:
    return users["standard_user"]


@pytest.fixture(scope="session")
def locked_out_user(users: dict) -> dict:
    return users["locked_out_user"]


@pytest.fixture
def checkout_data() -> dict:
    return generate_checkout_data()


@pytest.fixture
def page(browser, base_url):
    context = browser.new_context(base_url=base_url)
    page = context.new_page()
    page.set_default_timeout(DEFAULT_TIMEOUT)
    yield page
    context.close()


def _is_headless() -> bool:
    value = os.getenv("HEADLESS", "true").strip().lower()
    return value in {"1", "true", "yes"}


@pytest.fixture(scope="session")
def browser_type_launch_args() -> dict:
    return {"headless": _is_headless()}


@pytest.fixture
def login_page(page, base_url) -> LoginPage:
    return LoginPage(page, base_url)


@pytest.fixture
def products_page(page, base_url) -> ProductsPage:
    return ProductsPage(page, base_url)


@pytest.fixture
def cart_page(page, base_url) -> CartPage:
    return CartPage(page, base_url)


@pytest.fixture
def product_details_page(page, base_url) -> ProductDetailsPage:
    return ProductDetailsPage(page, base_url)


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if report.failed and report.when in {"setup", "call", "teardown"}:
        if not getattr(item, "_log_flushed", False):
            flush_logs()
            item._log_flushed = True


def pytest_runtest_setup(item):
    reset_logs()
    if hasattr(item, "_log_flushed"):
        delattr(item, "_log_flushed")


def pytest_sessionstart(session):
    configure_logging()
