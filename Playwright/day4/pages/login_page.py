from .base_page import BasePage
from playwright.sync_api import expect

class LoginPage(BasePage):
    URL = "https://www.saucedemo.com"

    def goto_login(self):
        return self.goto(self.URL)

    def login(self, username: str, password: str):
        self.page.get_by_placeholder("Username").fill(username)
        self.page.get_by_placeholder("Password").fill(password)
        self.page.get_by_role("button", name="Login").click()
        return self

    def should_have_error_message(self, expected_text: str):
        error_element = self.page.get_by_test_id("error")
        expect(error_element).to_be_visible()
        expect(error_element).to_contain_text(expected_text)
        return self