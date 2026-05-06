import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from .base_page import BasePage
from playwright.sync_api import expect
from utils.logger_config import logger

class CheckoutSummaryPage(BasePage):
    URL = "https://www.saucedemo.com/checkout-step-two.html"
    FINISH_BUTTON = "#finish"
    CANCEL_BUTTON = "#cancel"
    SUBTOTAL_LABEL = ".summary_subtotal_label"
    TAX_LABEL = ".summary_tax_label"
    TOTAL_LABEL = ".summary_total_label"

    def verify_url(self):
        logger.info(f"验证结算确认页面URL: {self.URL}")
        expect(self.page).to_have_url(self.URL)
        logger.info("结算确认页面URL验证通过")
        return self

    def get_subtotal(self) -> float:
        text = self.page.locator(self.SUBTOTAL_LABEL).text_content()
        subtotal = float(text.replace("Item total: $", ""))
        logger.info(f"商品小计: ${subtotal}")
        return subtotal

    def get_tax(self) -> float:
        text = self.page.locator(self.TAX_LABEL).text_content()
        tax = float(text.replace("Tax: $", ""))
        logger.info(f"税费: ${tax}")
        return tax

    def get_total(self) -> float:
        text = self.page.locator(self.TOTAL_LABEL).text_content()
        total = float(text.replace("Total: $", ""))
        logger.info(f"总价: ${total}")
        return total

    def verify_total_price(self, expected_total: float):
        actual_total = self.get_total()
        logger.info(f"验证总价 - 预期: ${expected_total}, 实际: ${actual_total}")
        assert abs(actual_total - expected_total) < 0.01, f"总价不匹配: 预期 ${expected_total}, 实际 ${actual_total}"
        logger.info("总价验证通过")
        return self

    def finish_checkout(self):
        logger.info("完成结算")
        self.click(self.FINISH_BUTTON, "完成按钮")
        return self

    def cancel_checkout(self):
        logger.info("取消结算")
        self.click(self.CANCEL_BUTTON, "取消按钮")
        return self