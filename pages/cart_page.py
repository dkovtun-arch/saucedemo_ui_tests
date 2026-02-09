from locators.cart_locators import CartLocators
from pages.base_page import BasePage


class CartPage(BasePage):
    def open(self) -> None:
        self.goto("/cart.html")

    def get_items_count(self) -> int:
        return self.get_count(CartLocators.CART_ITEMS)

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

    def checkout(self, first_name: str, last_name: str, postal_code: str) -> None:
        self.start_checkout()
        self.fill_checkout_info(first_name, last_name, postal_code)
        self.continue_checkout()
        self.finish_checkout()

    def get_complete_header(self) -> str:
        return self.get_text(CartLocators.COMPLETE_HEADER)

    def get_checkout_error(self) -> str:
        return self.get_text(CartLocators.CHECKOUT_ERROR)
