import pytest
import logging
import os
from playwright.sync_api import sync_playwright
from utils.logger_config import setup_test_logging
from utils.error_analyzer import analyze_and_fix

logger = setup_test_logging()

HEADLESS_MODE = os.getenv('HEADLESS', 'false').lower() == 'true'

@pytest.fixture(scope="session", autouse=True)
def setup_test_session():
    logger.info("=" * 60)
    logger.info("测试会话开始")
    logger.info("=" * 60)
    yield
    logger.info("=" * 60)
    logger.info("测试会话结束")
    logger.info("=" * 60)

@pytest.fixture(scope="function")
def page():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=HEADLESS_MODE)
        page = browser.new_page()
        
        page.on("console", lambda msg: logger.info(f"浏览器控制台: {msg.text}"))
        page.on("pageerror", lambda error: logger.error(f"页面错误: {error}"))
        
        try:
            yield page
        finally:
            browser.close()

@pytest.fixture(scope="function")
def browser():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=HEADLESS_MODE)
        try:
            yield browser
        finally:
            browser.close()

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    
    if report.when == "call":
        test_name = item.nodeid
        if report.passed:
            logger.info(f"✅ 测试通过: {test_name}")
        elif report.failed:
            logger.error(f"❌ 测试失败: {test_name}")
            if call.excinfo:
                logger.error(f"错误信息: {call.excinfo.value}")
                logger.error(f"错误类型: {call.excinfo.typename}")

@pytest.fixture(scope="function")
def error_analyzer():
    def _analyze(error_log: str):
        return analyze_and_fix(error_log)
    return _analyze

@pytest.fixture(scope="function")
def test_logger():
    return logger