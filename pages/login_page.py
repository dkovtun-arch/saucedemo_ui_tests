from locators.login_locators import LoginLocators
from pages.base_page import BasePage


class LoginPage(BasePage):
    def open(self) -> None:
        self.goto("/")

    def login(self, username: str, password: str) -> None:
        self.fill(LoginLocators.USERNAME_INPUT, username)
        self.fill(LoginLocators.PASSWORD_INPUT, password)
        self.click(LoginLocators.LOGIN_BUTTON)

    def get_error_message(self) -> str:
        return self.get_text(LoginLocators.ERROR_MESSAGE)

    def is_login_button_visible(self) -> bool:
        return self.is_visible(LoginLocators.LOGIN_BUTTON)
