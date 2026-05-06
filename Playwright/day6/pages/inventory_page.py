import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from .base_page import BasePage
from playwright.sync_api import expect
from utils.logger_config import logger

class InventoryPage(BasePage):
    URL = "https://www.saucedemo.com/inventory.html"
    ITEM_CONTAINER = ".inventory_item"
    ADD_TO_CART_BTN = "button.btn_inventory"
    SHOPPING_CART_BADGE = ".shopping_cart_badge"
    ITEM_NAME = ".inventory_item_name"
    ITEM_PRICE = ".inventory_item_price"
    SHOPPING_CART_LINK = ".shopping_cart_link"
    CHECKOUT_BUTTON = "#checkout"

    def verify_url(self):
        logger.info(f"验证当前URL: {self.URL}")
        expect(self.page).to_have_url(self.URL)
        logger.info("URL验证通过")
        return self

    def get_item_count(self) -> int:
        count = self.page.locator(self.ITEM_CONTAINER).count()
        logger.info(f"获取商品数量: {count}")
        return count

    def add_item_to_cart(self, item_name: str):
        logger.info(f"添加商品到购物车: {item_name}")
        item_locator = self.page.locator(self.ITEM_CONTAINER).filter(
            has_text=item_name
        )
        item_locator.locator(self.ADD_TO_CART_BTN).click()
        logger.info(f"商品 {item_name} 已添加到购物车")
        return self

    def get_cart_count(self) -> int:
        badge = self.page.locator(self.SHOPPING_CART_BADGE)
        if badge.is_visible():
            count = int(badge.text_content())
            logger.info(f"购物车商品数量: {count}")
            return count
        logger.info("购物车为空")
        return 0

    def verify_cart_count(self, expected_count: int):
        logger.info(f"验证购物车商品数量: {expected_count}")
        if expected_count > 0:
            expect(self.page.locator(self.SHOPPING_CART_BADGE)).to_have_text(
                str(expected_count)
            )
        logger.info("购物车数量验证通过")
        return self

    def get_item_price(self, item_name: str) -> float:
        logger.info(f"获取商品价格: {item_name}")
        item_locator = self.page.locator(self.ITEM_CONTAINER).filter(
            has_text=item_name
        )
        price_text = item_locator.locator(self.ITEM_PRICE).text_content()
        price = float(price_text.replace("$", ""))
        logger.info(f"商品 {item_name} 价格: ${price}")
        return price

    def go_to_cart(self):
        logger.info("进入购物车页面")
        self.click(self.SHOPPING_CART_LINK, "购物车链接")
        return self

    def go_to_checkout(self):
        logger.info("进入结算页面")
        self.click(self.CHECKOUT_BUTTON, "结算按钮")
        return self