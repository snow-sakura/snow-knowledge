from .base_page import BasePage
from playwright.sync_api import expect

class LoginPage(BasePage):
    USERNAME_INPUT = "#user-name"
    PASSWORD_INPUT = "#password"
    LOGIN_BUTTON = "#login-button"
    ERROR_MESSAGE = "[data-test='error']"
    URL = "https://www.saucedemo.com"

    def goto_login(self):
        return self.goto(self.URL)

    def login(self, username: str, password: str):
        self.fill(self.USERNAME_INPUT, username)
        self.fill(self.PASSWORD_INPUT, password)
        self.click(self.LOGIN_BUTTON)
        return self

    def should_have_error_message(self, expected_text: str):
        error_element = self.page.locator(self.ERROR_MESSAGE)
        expect(error_element).to_be_visible()
        expect(error_element).to_contain_text(expected_text)
        return self