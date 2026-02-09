from locators.product_details_locators import ProductDetailsLocators
from pages.base_page import BasePage


class ProductDetailsPage(BasePage):
    def get_name(self) -> str:
        return self.get_text(ProductDetailsLocators.NAME)

    def get_price(self) -> str:
        return self.get_text(ProductDetailsLocators.PRICE)

    def back_to_products(self) -> None:
        self.click(ProductDetailsLocators.BACK_TO_PRODUCTS)
