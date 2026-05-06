from .base_page import BasePage
from playwright.sync_api import expect

class InventoryPage(BasePage):
    URL = "https://www.saucedemo.com/inventory.html"
    ITEM_CONTAINER = ".inventory_item"
    ADD_TO_CART_BTN = "button.btn_inventory"
    SHOPPING_CART_BADGE = ".shopping_cart_badge"
    ITEM_NAME = ".inventory_item_name"

    def verify_url(self):
        expect(self.page).to_have_url(self.URL)
        return self

    def get_item_count(self) -> int:
        return self.page.locator(self.ITEM_CONTAINER).count()

    def add_item_to_cart(self, item_name: str):
        item_locator = self.page.locator(self.ITEM_CONTAINER).filter(
            has_text=item_name
        )
        item_locator.locator(self.ADD_TO_CART_BTN).click()
        return self

    def get_cart_count(self) -> int:
        badge = self.page.locator(self.SHOPPING_CART_BADGE)
        if badge.is_visible():
            return int(badge.text_content())
        return 0

    def verify_cart_count(self, expected_count: int):
        if expected_count > 0:
            expect(self.page.locator(self.SHOPPING_CART_BADGE)).to_have_text(
                str(expected_count)
            )
        return self