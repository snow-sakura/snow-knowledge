import pytest
from playwright.sync_api import expect
from pages.login_page import LoginPage

@pytest.mark.parametrize("username,password,should_succeed", [
    ("standard_user", "secret_sauce", True),   # 用例1：成功
    ("locked_out_user", "secret_sauce", False),# 用例2：失败
    ("", "secret_sauce", False),               # 用例3：失败（空用户）
    ("standard_user", "", False),              # 用例4：失败（空密码）
    ("wrong_user", "wrong_pass", False),       # 用例5：失败（错误凭据）
])
def test_login(page, username, password, should_succeed):
    login_page = LoginPage(page)
    login_page.goto_login().login(username, password)
    
    if should_succeed:
        expect(page).to_have_url("https://www.saucedemo.com/inventory.html")
    else:
        expect(page.locator("[data-test='error']")).to_be_visible()