import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from .base_page import BasePage
from playwright.sync_api import expect
from utils.logger_config import logger

class CheckoutPage(BasePage):
    URL = "https://www.saucedemo.com/checkout-step-one.html"
    FIRST_NAME = "#first-name"
    LAST_NAME = "#last-name"
    POSTAL_CODE = "#postal-code"
    CONTINUE_BUTTON = "#continue"
    CANCEL_BUTTON = "#cancel"
    ERROR_MESSAGE = "[data-test='error']"

    def verify_url(self):
        logger.info(f"验证结算页面URL: {self.URL}")
        expect(self.page).to_have_url(self.URL)
        logger.info("结算页面URL验证通过")
        return self

    def fill_checkout_form(self, first_name: str, last_name: str, postal_code: str):
        logger.info(f"填写结算表单 - 姓名: {first_name} {last_name}, 邮编: {postal_code}")
        self.fill(self.FIRST_NAME, first_name, "名字")
        self.fill(self.LAST_NAME, last_name, "姓氏")
        self.fill(self.POSTAL_CODE, postal_code, "邮编")
        return self

    def continue_checkout(self):
        logger.info("继续结算")
        self.click(self.CONTINUE_BUTTON, "继续按钮")
        return self

    def cancel_checkout(self):
        logger.info("取消结算")
        self.click(self.CANCEL_BUTTON, "取消按钮")
        return self

    def should_have_error_message(self, expected_text: str):
        logger.info(f"验证错误消息: {expected_text}")
        error_element = self.page.locator(self.ERROR_MESSAGE)
        expect(error_element).to_be_visible()
        expect(error_element).to_contain_text(expected_text)
        logger.info("错误消息验证通过")
        return self