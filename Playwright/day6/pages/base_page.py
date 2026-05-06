from playwright.sync_api import Page, expect
from utils.logger_config import logger

class BasePage:
    def __init__(self, page: Page):
        self.page = page
        logger.info(f"初始化页面对象: {self.__class__.__name__}")

    def goto(self, url: str):
        logger.info(f"导航到页面: {url}")
        self.page.goto(url)
        logger.info(f"页面加载完成: {self.page.url}")
        return self

    def fill(self, selector: str, value: str, description: str = ""):
        log_msg = f"输入文本到 {selector}"
        if description:
            log_msg += f" ({description})"
        logger.info(f"{log_msg}: {value}")
        self.page.locator(selector).fill(value)
        return self

    def click(self, selector: str, description: str = ""):
        log_msg = f"点击元素 {selector}"
        if description:
            log_msg += f" ({description})"
        logger.info(log_msg)
        self.page.locator(selector).click()
        return self

    def wait_for_selector(self, selector: str, timeout: int = 5000, description: str = ""):
        log_msg = f"等待元素出现: {selector}"
        if description:
            log_msg += f" ({description})"
        logger.info(f"{log_msg}, 超时时间: {timeout}ms")
        self.page.wait_for_selector(selector, timeout=timeout)
        return self

    def get_text(self, selector: str) -> str:
        text = self.page.locator(selector).text_content()
        logger.info(f"获取元素 {selector} 的文本: {text}")
        return text

    def get_title(self) -> str:
        title = self.page.title()
        logger.info(f"获取页面标题: {title}")
        return title

    def screenshot(self, filename: str):
        logger.info(f"保存截图: {filename}")
        self.page.screenshot(path=filename)
        return self

    def wait_for_load_state(self, state: str = "networkidle"):
        logger.info(f"等待页面状态: {state}")
        self.page.wait_for_load_state(state)
        return self