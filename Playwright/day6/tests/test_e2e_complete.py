import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pytest
import json
from playwright.sync_api import expect
from pages import LoginPage, InventoryPage, CartPage, CheckoutPage, CheckoutSummaryPage
from utils.logger_config import logger

def load_purchase_data():
    data_path = os.path.join(os.path.dirname(__file__), "..", "data", "purchase_data.json")
    with open(data_path, "r", encoding="utf-8") as f:
        return json.load(f)

@pytest.mark.parametrize("purchase_data", load_purchase_data())
def test_complete_purchase_flow(page, purchase_data):
    """
    完整的端到端购买流程测试（数据驱动）
    包含：登录 -> 选择商品 -> 添加购物车 -> 结算 -> 验证总价
    """
    logger.info("=" * 60)
    logger.info(f"开始执行完整购买流程测试: {purchase_data['desc']}")
    logger.info("=" * 60)

    login_page = LoginPage(page)
    inventory_page = InventoryPage(page)
    cart_page = CartPage(page)
    checkout_page = CheckoutPage(page)
    summary_page = CheckoutSummaryPage(page)

    login_page.goto_login()
    logger.info("步骤1: 打开登录页面")
    expect(page).to_have_title("Swag Labs")
    logger.info("✅ 页面标题验证通过")

    login_page.login(purchase_data['username'], purchase_data['password'])
    logger.info(f"步骤2: 登录 - 用户名: {purchase_data['username']}")
    login_page.verify_login_success()
    logger.info("✅ 登录成功验证通过")

    item_name = purchase_data['item_name']
    item_price = inventory_page.get_item_price(item_name)
    logger.info(f"步骤3: 获取商品价格 - {item_name}: ${item_price}")

    inventory_page.add_item_to_cart(item_name)
    logger.info(f"步骤4: 添加商品到购物车: {item_name}")
    inventory_page.verify_cart_count(1)
    logger.info("✅ 购物车数量验证通过")

    inventory_page.go_to_cart()
    logger.info("步骤5: 进入购物车页面")
    cart_page.verify_url()
    logger.info("✅ 购物车页面URL验证通过")

    cart_page.go_to_checkout()
    logger.info("步骤6: 进入结算页面")
    checkout_page.verify_url()
    logger.info("✅ 结算页面URL验证通过")

    checkout_page.fill_checkout_form(
        purchase_data['first_name'],
        purchase_data['last_name'],
        purchase_data['postal_code']
    )
    logger.info(f"步骤7: 填写结算表单 - {purchase_data['first_name']} {purchase_data['last_name']}")
    checkout_page.continue_checkout()
    logger.info("点击 Continue 按钮")

    summary_page.verify_url()
    logger.info("步骤8: 进入结算确认页面")

    shipping_cost = 0.90
    expected_total = item_price + shipping_cost
    logger.info(f"步骤9: 验证总价 - 商品: ${item_price}, 运费: ${shipping_cost}, 总计: ${expected_total}")

    summary_page.verify_total_price(expected_total)
    logger.info("✅ 总价验证通过")

    summary_page.finish_checkout()
    logger.info("步骤10: 完成结算")

    logger.info("=" * 60)
    logger.info(f"完整购买流程测试完成: {purchase_data['desc']}")
    logger.info("=" * 60)

def test_multi_item_purchase(page):
    """
    多商品购买测试
    """
    logger.info("开始执行多商品购买测试")

    login_page = LoginPage(page)
    inventory_page = InventoryPage(page)
    cart_page = CartPage(page)
    checkout_page = CheckoutPage(page)
    summary_page = CheckoutSummaryPage(page)

    login_page.goto_login().login("standard_user", "secret_sauce")
    logger.info("登录成功")

    items_to_buy = [
        "Sauce Labs Backpack",
        "Sauce Labs Bike Light"
    ]

    total_price = 0.0
    for item_name in items_to_buy:
        item_price = inventory_page.get_item_price(item_name)
        total_price += item_price
        inventory_page.add_item_to_cart(item_name)
        logger.info(f"添加商品: {item_name}, 价格: ${item_price}")

    inventory_page.verify_cart_count(len(items_to_buy))
    logger.info(f"购物车商品数量: {len(items_to_buy)}")

    inventory_page.go_to_cart()
    cart_page.verify_url()

    cart_page.go_to_checkout()
    checkout_page.verify_url()

    checkout_page.fill_checkout_form("Test", "User", "54321")
    checkout_page.continue_checkout()

    summary_page.verify_url()

    shipping_cost = 0.90
    expected_total = total_price + shipping_cost
    logger.info(f"验证总价 - 商品总计: ${total_price}, 运费: ${shipping_cost}, 总计: ${expected_total}")

    summary_page.verify_total_price(expected_total)
    logger.info("✅ 多商品总价验证通过")

    logger.info("多商品购买测试完成")

def test_purchase_with_error_handling(page):
    """
    带错误处理的购买测试
    """
    logger.info("开始执行带错误处理的购买测试")

    try:
        login_page = LoginPage(page)
        login_page.goto_login()

        logger.info("尝试使用错误密码登录")
        login_page.login("standard_user", "wrong_password")

        login_page.should_have_error_message("Username and password do not match")
        logger.info("✅ 错误消息验证通过")

        logger.info("使用正确密码重新登录")
        login_page.goto_login().login("standard_user", "secret_sauce")
        login_page.verify_login_success()
        logger.info("✅ 重新登录成功")

    except Exception as e:
        logger.error(f"测试过程中出现异常: {e}")
        page.screenshot(path="error_screenshot.png")
        logger.info("已保存错误截图: error_screenshot.png")
        raise

    logger.info("带错误处理的购买测试完成")

if __name__ == "__main__":
    pytest.main([__file__, "-v", "-s"])