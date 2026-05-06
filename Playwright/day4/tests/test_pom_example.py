import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from playwright.sync_api import sync_playwright
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage

def test_login_success():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        login_page = LoginPage(page)
        login_page.goto_login().login("standard_user", "secret_sauce")

        inventory_page = InventoryPage(page)
        inventory_page.verify_url()
        
        item_count = inventory_page.get_item_count()
        print(f"页面上有 {item_count} 个商品")

        browser.close()

def test_login_failed():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        login_page = LoginPage(page)
        login_page.goto_login().login("locked_out_user", "secret_sauce")
        login_page.should_have_error_message("Sorry, this user has been locked out.")

        browser.close()

def test_add_to_cart():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        login_page = LoginPage(page)
        login_page.goto_login().login("standard_user", "secret_sauce")

        inventory_page = InventoryPage(page)
        inventory_page.add_item_to_cart("Sauce Labs Backpack")
        inventory_page.verify_cart_count(1)

        print(f"购物车中有 {inventory_page.get_cart_count()} 件商品")

        browser.close()

if __name__ == "__main__":
    test_login_success()
    test_login_failed()
    test_add_to_cart()