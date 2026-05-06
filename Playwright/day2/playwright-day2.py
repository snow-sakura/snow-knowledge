from playwright.sync_api import sync_playwright
import time

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://www.saucedemo.com")

    # Day1用的是CSS选择器：page.fill("#user-name", ...)
    # Day2用推荐定位：更稳、更好读
    page.get_by_placeholder("Username").fill("standard_user")
    page.get_by_placeholder("Password").fill("secret_sauce")
    page.get_by_role("button", name="Login").click()

    # 登录后定位商品
    items = page.locator(".inventory_item")
    print(f"页面上有 {items.count()} 个商品")

    time.sleep(10)
    page.close()
    browser.close()