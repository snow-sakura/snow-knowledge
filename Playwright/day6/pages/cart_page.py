import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from .base_page import BasePage
from playwright.sync_api import expect
from utils.logger_config import logger

class CartPage(BasePage):
    URL = "https://www.saucedemo.com/cart.html"
    CHECKOUT_BUTTON = "#checkout"
    CONTINUE_SHOPPING_BUTTON = "#continue-shopping"
    CART_ITEM = ".cart_item"
    ITEM_NAME = ".inventory_item_name"
    ITEM_PRICE = ".inventory_item_price"

    def verify_url(self):
        logger.info(f"验证购物车页面URL: {self.URL}")
        expect(self.page).to_have_url(self.URL)
        logger.info("购物车页面URL验证通过")
        return self

    def get_cart_items_count(self) -> int:
        count = self.page.locator(self.CART_ITEM).count()
        logger.info(f"购物车商品数量: {count}")
        return count

    def go_to_checkout(self):
        logger.info("点击结算按钮")
        self.click(self.CHECKOUT_BUTTON, "结算按钮")
        return self

    def continue_shopping(self):
        logger.info("继续购物")
        self.click(self.CONTINUE_SHOPPING_BUTTON, "继续购物按钮")
        return self