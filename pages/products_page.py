from locators.products_locators import ProductsLocators
from pages.base_page import BasePage


class ProductsPage(BasePage):
    def open(self) -> None:
        self.goto("/inventory.html")

    def add_backpack_to_cart(self) -> None:
        self.click(ProductsLocators.ADD_TO_CART_BACKPACK)

    def add_bike_light_to_cart(self) -> None:
        self.click(ProductsLocators.ADD_TO_CART_BIKE_LIGHT)

    def remove_backpack_from_cart(self) -> None:
        self.click(ProductsLocators.REMOVE_BACKPACK)

    def get_inventory_count(self) -> int:
        return self.get_count(ProductsLocators.INVENTORY_ITEMS)

    def get_inventory_names(self) -> list[str]:
        return self.page.locator(ProductsLocators.INVENTORY_ITEM_NAME).all_inner_texts()

    def get_inventory_prices(self) -> list[float]:
        raw_prices = self.page.locator(
            ProductsLocators.INVENTORY_ITEM_PRICE
        ).all_inner_texts()
        return [float(value.replace("$", "")) for value in raw_prices]

    def get_cart_badge_value(self) -> str:
        badge = self.page.locator(ProductsLocators.CART_BADGE)
        if badge.count() == 0:
            return "0"
        return badge.inner_text()

    def go_to_cart(self) -> None:
        self.click(ProductsLocators.CART_LINK)

    def open_first_item_details(self) -> None:
        self.page.locator(ProductsLocators.INVENTORY_ITEM_LINK).first.click()

    def sort_by(self, value: str) -> None:
        self.page.wait_for_url("**/inventory.html")
        self.page.locator(ProductsLocators.INVENTORY_ITEMS).first.wait_for(
            state="visible"
        )
        dropdown = self.page.locator(ProductsLocators.SORT_DROPDOWN)
        dropdown.wait_for(state="visible")
        dropdown.select_option(value)

    def logout(self) -> None:
        self.click(ProductsLocators.MENU_BUTTON)
        self.click(ProductsLocators.LOGOUT_LINK)
