import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pytest
from playwright.sync_api import expect
from pages import LoginPage, InventoryPage, CartPage, CheckoutPage, CheckoutSummaryPage
from utils.logger_config import logger

def test_e2e_purchase(page):
    """
    AI生成的完整端到端测试用例
    业务流程：登录 -> 添加商品 -> 购物车 -> 结算 -> 验证总价
    """
    logger.info("=" * 60)
    logger.info("开始执行AI生成的端到端测试")
    logger.info("=" * 60)

    login_page = LoginPage(page)
    inventory_page = InventoryPage(page)
    cart_page = CartPage(page)
    checkout_page = CheckoutPage(page)
    summary_page = CheckoutSummaryPage(page)

    login_page.goto_login()
    logger.info("步骤1: 打开电商网站并验证标题")
    expect(page).to_have_title("Swag Labs")
    logger.info("✅ 页面标题验证通过")

    login_page.login("standard_user", "secret_sauce")
    logger.info("步骤2: 使用 standard_user / secret_sauce 登录")
    login_page.verify_login_success()
    logger.info("✅ 登录成功验证通过")

    item_name = "Sauce Labs Backpack"
    item_price = inventory_page.get_item_price(item_name)
    logger.info(f"步骤3: 获取商品价格 - {item_name}: ${item_price}")

    inventory_page.add_item_to_cart(item_name)
    logger.info(f"步骤4: 把第一个商品({item_name})加入购物车")
    inventory_page.verify_cart_count(1)
    logger.info("✅ 购物车角标数量验证通过")

    inventory_page.go_to_cart()
    logger.info("步骤5: 进入购物车页面")
    cart_page.verify_url()
    logger.info("✅ 购物车页面URL验证通过")

    cart_page.go_to_checkout()
    logger.info("步骤6: 点击结算按钮")
    checkout_page.verify_url()
    logger.info("✅ 结算页面URL验证通过")

    checkout_page.fill_checkout_form("John", "Doe", "12345")
    logger.info("步骤7: 填写表单 - FirstName=John, LastName=Doe, Zip=12345")
    checkout_page.continue_checkout()
    logger.info("点击 Continue 按钮")

    summary_page.verify_url()
    logger.info("步骤8: 进入结算确认页面")

    shipping_cost = 0.90
    expected_total = item_price + shipping_cost
    logger.info(f"步骤9: 验证总价 - 商品价格: ${item_price}, 运费: ${shipping_cost}, 预期总价: ${expected_total}")

    summary_page.verify_total_price(expected_total)
    logger.info("✅ 总价验证通过")

    logger.info("=" * 60)
    logger.info("AI生成的端到端测试执行完成")
    logger.info("=" * 60)

def test_login_with_ai_assertions(page):
    """
    AI生成的登录测试，包含多种断言方式
    """
    logger.info("开始执行AI生成的登录测试")

    login_page = LoginPage(page)
    login_page.goto_login()

    logger.info("步骤1: URL跳转断言")
    expect(page).to_have_url("https://www.saucedemo.com/")
    logger.info("✅ URL断言通过")

    logger.info("步骤2: 页面标题断言")
    expect(page).to_have_title("Swag Labs")
    logger.info("✅ 标题断言通过")

    logger.info("步骤3: 登录操作")
    login_page.login("standard_user", "secret_sauce")

    logger.info("步骤4: 登录后URL断言")
    expect(page).to_have_url("https://www.saucedemo.com/inventory.html")
    logger.info("✅ 登录后URL断言通过")

    logger.info("步骤5: 页面元素可见性断言")
    inventory_page = InventoryPage(page)
    expect(inventory_page.page.locator(".inventory_list")).to_be_visible()
    logger.info("✅ 商品列表可见性断言通过")

    logger.info("步骤6: Cookie断言")
    cookies = page.context.cookies()
    logger.info(f"当前Cookies数量: {len(cookies)}")
    assert len(cookies) > 0, "登录后应该有Cookie"
    logger.info("✅ Cookie断言通过")

    logger.info("AI生成的登录测试执行完成")

def test_error_handling_with_ai(page, error_analyzer):
    """
    演示AI错误分析工具的使用
    """
    logger.info("开始演示AI错误分析工具")

    try:
        login_page = LoginPage(page)
        login_page.goto_login()

        logger.info("故意使用错误的定位器来触发错误")
        page.click("#wrong-button-id")
    except Exception as e:
        error_log = str(e)
        logger.error(f"捕获到错误: {error_log}")

        logger.info("使用AI错误分析工具分析错误")
        result = error_analyzer(error_log)

        logger.info(f"错误类型: {result['error_type']}")
        logger.info(f"可能原因: {result['possible_causes']}")
        logger.info(f"解决方案: {result['solutions']}")

        logger.info("AI错误分析演示完成")

if __name__ == "__main__":
    pytest.main([__file__, "-v", "-s"])