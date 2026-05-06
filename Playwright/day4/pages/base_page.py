from playwright.sync_api import Page, expect, Locator

class BasePage:
    def __init__(self, page: Page):
        self.page = page

    def goto(self, url: str):
        self.page.goto(url)
        return self

    def fill(self, locator, value: str):
        if isinstance(locator, str):
            self.page.locator(locator).fill(value)
        else:
            locator.fill(value)
        return self

    def click(self, locator):
        if isinstance(locator, str):
            self.page.locator(locator).click()
        else:
            locator.click()
        return self

    def wait_for_selector(self, selector: str, timeout: int = 5000):
        self.page.wait_for_selector(selector, timeout=timeout)
        return self

    def get_text(self, locator) -> str:
        if isinstance(locator, str):
            return self.page.locator(locator).text_content()
        else:
            return locator.text_content()

    def get_title(self) -> str:
        return self.page.title()