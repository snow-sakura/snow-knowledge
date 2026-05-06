from .base_page import BasePage
from playwright.sync_api import expect
from utils.logger_config import logger

class LoginPage(BasePage):
    USERNAME_INPUT = "#user-name"
    PASSWORD_INPUT = "#password"
    LOGIN_BUTTON = "#login-button"
    ERROR_MESSAGE = "[data-test='error']"
    URL = "https://www.saucedemo.com"

    def goto_login(self):
        logger.info("跳转到登录页面")
        return self.goto(self.URL)

    def login(self, username: str, password: str):
        logger.info(f"执行登录操作 - 用户名: {username}")
        self.fill(self.USERNAME_INPUT, username, "用户名输入框")
        logger.info(f"输入文本到 {self.PASSWORD_INPUT} (密码输入框): ***")
        self.page.locator(self.PASSWORD_INPUT).fill(password)
        self.click(self.LOGIN_BUTTON, "登录按钮")
        logger.info("登录操作完成")
        return self

    def should_have_error_message(self, expected_text: str):
        logger.info(f"验证错误消息: {expected_text}")
        error_element = self.page.locator(self.ERROR_MESSAGE)
        expect(error_element).to_be_visible()
        expect(error_element).to_contain_text(expected_text)
        logger.info("错误消息验证通过")
        return self

    def verify_login_success(self):
        logger.info("验证登录成功")
        expect(self.page).to_have_url("https://www.saucedemo.com/inventory.html")
        logger.info("登录成功验证通过")
        return self