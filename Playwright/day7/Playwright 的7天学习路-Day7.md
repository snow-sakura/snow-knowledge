**项目核心框架与代码实例**：

### 一、 项目目标与结构

**1. 实战目标**
独立完成对一个电商网站（SauceDemo）核心流程的测试，覆盖：
*   登录验证（正常/异常）
*   商品浏览与操作
*   购物车完整流程（添加、移除、结算）

**2. 项目目录结构（工程化范本）**
文档给出了一个标准化的项目结构，这是代码可维护性的基础：
```
day7_project/
├── conftest.py           # 核心配置：自动管理浏览器启动和关闭
├── run_all.py            # 一键运行脚本
├── pages/                # 【页面对象层】：每个页面一个类
│   ├── login_page.py
│   ├── inventory_page.py
│   └── cart_page.py
├── tests/                # 【测试用例层】：存放所有测试
│   └── test_shopping_flow.py
├── data/                 # 【测试数据层】：如JSON文件驱动
│   └── login_data.json
└── utils/                # 【工具层】：如日志记录
    └── logger.py
```

### 二、 核心代码实例解析

**1. 页面对象模型（Page Object）示例：登录页**
这是PO模式的具体实现，将页面元素和操作封装在一个类中。
```python
# pages/login_page.py
from playwright.sync_api import Page, expect

class LoginPage:
    # 1. 元素定位器集中管理
    USERNAME = "#user-name"
    PASSWORD = "#password"
    LOGIN_BTN = "#login-button"
    ERROR_MSG = "[data-test='error']"

    def __init__(self, page: Page):
        self.page = page

    def goto(self):
        # 2. 页面跳转方法
        self.page.goto("https://www.saucedemo.com")
        return self

    def login(self, username: str, password: str):
        # 3. 关键业务操作：登录
        self.page.fill(self.USERNAME, username)
        self.page.fill(self.PASSWORD, password)
        self.page.click(self.LOGIN_BTN)
        return self

    def login_as_standard(self):
        # 4. 封装常用登录方式
        return self.login("standard_user", "secret_sauce")

    def assert_error(self, text: str = ""):
        # 5. 页面级断言方法
        expect(self.page.locator(self.ERROR_MSG)).to_be_visible()
        if text:
            expect(self.page.locator(self.ERROR_MSG)).to_contain_text(text)
```

**2. 测试用例示例**
测试用例基于页面对象编写，非常清晰，只关注业务流。
```python
# tests/test_shopping_flow.py
import pytest
from pages import LoginPage, InventoryPage, CartPage

class TestShoppingFlow:
    def test_add_to_cart(self, page):
        """测试：添加商品到购物车"""
        # 链式调用，流程一目了然
        LoginPage(page).goto().login_as_standard()
        InventoryPage(page).add_item(0).assert_cart_badge("1")

    def test_invalid_login(self, page):
        """测试：多种异常登录场景"""
        login = LoginPage(page)
        # 场景1：用户名为空
        login.goto().login("", "secret_sauce")
        login.assert_error("Username is required")
        # 场景2：密码为空
        login.goto().login("standard_user", "")
        login.assert_error("Password is required")
```

**3. 关键配置：自动管理浏览器（conftest.py）**
此配置让每个测试用例自动获得一个全新的浏览器页面，无需手动管理。
```python
# conftest.py
import pytest
from playwright.sync_api import sync_playwright

@pytest.fixture(scope="function")
def page():
    with sync_playwright() as p:
        # 启动浏览器（headed=False为无头模式，适合CI）
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        yield page  # 将page对象提供给测试用例
        browser.close() # 测试结束后自动关闭浏览器
```

### 三、 如何运行与验证

在配置好上述结构的项目中，你只需要在终端执行简单命令：

```bash
# 运行所有测试
pytest tests/ -v

# 运行特定测试
pytest tests/test_shopping_flow.py::TestShoppingFlow::test_add_to_cart -v

# 如果想要看浏览器操作过程，可加上 --headed
pytest tests/ -v --headed
```

**预期运行结果**（文档中给出的示例）：
```
$ pytest tests/ -v
test_shopping_flow.py::TestShoppingFlow::test_login_and_browse PASSED
test_shopping_flow.py::TestShoppingFlow::test_add_to_cart PASSED
...
======================== 4 passed in 12.5s ========================
```
这表示4个测试用例全部通过，总耗时约12.5秒。

### 四、 项目后续优化建议（来自文档）

文档在最后部分提供了项目落地后的几个实用进阶方向：

1.  **生成好看的报告**：使用 `allure-pytest`，一行命令生成带截图、图表分析的HTML报告。
2.  **加快运行速度**：使用 `pytest-xdist` 进行并行测试（例如 `pytest -n 4`）。
3.  **团队共享与集成**：将代码上传Git，并接入CI/CD（如GitHub Actions），实现自动化执行。

**总结**：这篇文档的本质是**一份“开箱即用”的实战项目包说明和模板**。它没有深入讲解语法，而是直接给出了一个**最佳实践的工程结构、可复用的代码片段和清晰的运行指令**，让你能立即动手，在实践中巩固前6天所学的定位、PO模式、断言等所有技能，并了解一个完整项目应该如何组织。文档明确指出，完整的可运行源码需要在对应的知识星球获取。