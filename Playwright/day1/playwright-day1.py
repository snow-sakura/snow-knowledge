from playwright.sync_api import sync_playwright
import time

with sync_playwright() as p:
    # 打开浏览器
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()

    # 打开SauceDemo练习网站
    page.goto("https://www.saucedemo.com")

    # 输入用户名和密码
    page.fill("#user-name", "standard_user")
    page.fill("#password", "secret_sauce")

    # 点击登录按钮
    page.click("#login-button")

    # 打印页面标题，确认登录成功
    print("登录成功！" if "Swag Labs" in page.title() else "登录失败")
    print(page.title())

    # 等待10秒，确保页面加载完成
    time.sleep(10)
    # 关闭页面
    page.close()
    # 关闭浏览器
    browser.close()