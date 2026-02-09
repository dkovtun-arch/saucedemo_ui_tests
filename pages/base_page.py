from playwright.sync_api import Page

from utils.logger import get_logger


class BasePage:
    def __init__(self, page: Page, base_url: str):
        self.page = page
        self.base_url = base_url
        self.logger = get_logger(self.__class__.__name__)

    def goto(self, path: str = "/") -> None:
        url = path if path.startswith("http") else f"{self.base_url}{path}"
        self.logger.info("Go to %s", url)
        self.page.goto(url)

    def click(self, locator: str) -> None:
        self.logger.info("Click %s", locator)
        self.page.locator(locator).click()

    def fill(self, locator: str, value: str) -> None:
        self.logger.info("Fill %s", locator)
        self.page.locator(locator).fill(value)

    def get_text(self, locator: str) -> str:
        self.logger.info("Get text from %s", locator)
        return self.page.locator(locator).inner_text()

    def is_visible(self, locator: str) -> bool:
        self.logger.info("Check visible %s", locator)
        return self.page.locator(locator).is_visible()

    def get_count(self, locator: str) -> int:
        self.logger.info("Get count for %s", locator)
        return self.page.locator(locator).count()

    def get_title(self) -> str:
        self.logger.info("Get page title")
        return self.page.title()
