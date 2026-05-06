from playwright.sync_api import Page, expect

class BasePage:
    def __init__(self, page: Page):
        self.page = page

    def goto(self, url: str):
        self.page.goto(url)
        return self

    def fill(self, selector: str, value: str):
        self.page.locator(selector).fill(value)
        return self

    def click(self, selector: str):
        self.page.locator(selector).click()
        return self

    def wait_for_selector(self, selector: str, timeout: int = 5000):
        self.page.wait_for_selector(selector, timeout=timeout)
        return self

    def get_text(self, selector: str) -> str:
        return self.page.locator(selector).text_content()

    def get_title(self) -> str:
        return self.page.title()