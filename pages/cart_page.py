from locators.cart_locators import CartLocators
from pages.base_page import BasePage


class CartPage(BasePage):
    def open(self) -> None:
        self.goto("/cart.html")

    def get_items_count(self) -> int:
        return self.get_count(CartLocators.CART_ITEMS)

    def get_item_names(self) -> list[str]:
        return self.page.locator(CartLocators.CART_ITEM_NAME).all_inner_texts()

    def get_item_prices(self) -> list[float]:
        raw_prices = self.page.locator(CartLocators.CART_ITEM_PRICE).all_inner_texts()
        return [float(value.replace("$", "")) for value in raw_prices]

    def continue_shopping(self) -> None:
        self.click(CartLocators.CONTINUE_SHOPPING)

    def remove_backpack(self) -> None:
        self.click(CartLocators.REMOVE_BACKPACK)

    def start_checkout(self) -> None:
        self.click(CartLocators.CHECKOUT_BUTTON)

    def fill_checkout_info(
        self, first_name: str, last_name: str, postal_code: str
    ) -> None:
        self.fill(CartLocators.FIRST_NAME, first_name)
        self.fill(CartLocators.LAST_NAME, last_name)
        self.fill(CartLocators.POSTAL_CODE, postal_code)

    def continue_checkout(self) -> None:
        self.click(CartLocators.CONTINUE_BUTTON)

    def finish_checkout(self) -> None:
        self.click(CartLocators.FINISH_BUTTON)

    def cancel_checkout(self) -> None:
        self.click(CartLocators.CANCEL_BUTTON)

    def checkout(self, first_name: str, last_name: str, postal_code: str) -> None:
        self.start_checkout()
        self.fill_checkout_info(first_name, last_name, postal_code)
        self.continue_checkout()
        self.finish_checkout()

    def get_complete_header(self) -> str:
        return self.get_text(CartLocators.COMPLETE_HEADER)

    def get_checkout_error(self) -> str:
        return self.get_text(CartLocators.CHECKOUT_ERROR)

    def get_summary_item_total(self) -> float:
        return self._extract_amount(self.get_text(CartLocators.SUMMARY_SUBTOTAL))

    def get_summary_tax(self) -> float:
        return self._extract_amount(self.get_text(CartLocators.SUMMARY_TAX))

    def get_summary_total(self) -> float:
        return self._extract_amount(self.get_text(CartLocators.SUMMARY_TOTAL))

    @staticmethod
    def _extract_amount(text: str) -> float:
        cleaned = text.split("$")[-1].strip()
        return float(cleaned)
