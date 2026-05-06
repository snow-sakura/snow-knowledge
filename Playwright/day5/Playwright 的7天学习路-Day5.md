### **数据驱动测试：一套代码，多组数据**

其核心目标是：用**一个**测试函数，通过注入不同的数据，来运行**多个**测试场景，彻底告别复制粘贴。

文档以测试登录功能为例，展示了三种主流实现方式。

#### **1. 原始问题：重复的5个函数**
测试5种登录情况，需要写5个几乎一样的函数，仅数据不同：
```python
def test_login_success():
    login("standard_user", "secret_sauce") # 断言成功
def test_login_locked():
    login("locked_out_user", "secret_sauce") # 断言失败
# ... 还有3个类似的函数
```

#### **2. 解决方案一：pytest参数化（代码内嵌数据）**
使用 `@pytest.mark.parametrize` 装饰器，将多组数据直接绑定到一个测试函数上。
```python
import pytest
@pytest.mark.parametrize("username,password,should_succeed", [
    ("standard_user", "secret_sauce", True),   # 用例1：成功
    ("locked_out_user", "secret_sauce", False),# 用例2：失败
    ("", "secret_sauce", False),               # 用例3：失败（空用户）
    ("standard_user", "", False),              # 用例4：失败（空密码）
    ("wrong_user", "wrong_pass", False),       # 用例5：失败（错误凭据）
])
def test_login(page, username, password, should_succeed):
    page.goto("https://www.saucedemo.com")
    page.fill("#user-name", username)
    page.fill("#password", password)
    page.click("#login-button")
    if should_succeed:
        expect(page).to_have_url("**/inventory.html**")
    else:
        expect(page.locator("[data-test='error']")).to_be_visible()
```
运行 `pytest test_login.py -v`，你会看到**5个独立的测试用例**被执行。

#### **3. 解决方案二：JSON文件驱动（数据分离）**
将测试数据存入独立的JSON文件，实现数据与代码的完全分离。
**数据文件 (`login_data.json`):**
```json
[
  {
    "username": "standard_user",
    "password": "secret_sauce",
    "expected_success": true,
    "desc": "正常用户登录"
  },
  {
    "username": "locked_out_user",
    "password": "secret_sauce",
    "expected_success": false,
    "desc": "被锁用户登录"
  }
  // ... 更多数据
]
```
**测试代码:**
```python
import json
def load_test_data(filepath):
    with open(filepath, "r", encoding="utf-8") as f:
        return json.load(f)
def test_login_from_json(page):
    test_data = load_test_data("login_data.json")
    for data in test_data:
        # 使用 data['username'], data['password'] 等进行测试
        # 断言逻辑根据 data['expected_success'] 判断
```

#### **4. 解决方案三：CSV文件驱动（便于表格编辑）**
使用CSV文件存储数据，方便测试人员在Excel中编辑和维护。
**数据文件 (`login_data.csv`):**
```
username,password,expected_success,desc
standard_user,secret_sauce,true,正常用户登录
locked_out_user,secret_sauce,false,被锁用户登录
,secret_sauce,false,空用户名
standard_user,,false,空密码
```
**测试代码:**
```python
import csv
def load_csv_data(filepath):
    with open(filepath, "r", encoding="utf-8") as f:
        return list(csv.DictReader(f))
# 使用方式与JSON类似，遍历读取的数据进行测试
```

#### **5. 辅助工具：conftest.py**
通过 `conftest.py` 文件配置浏览器夹具，测试函数无需自己管理浏览器生命周期，直接使用 `page` 参数即可。
```python
# conftest.py
import pytest
from playwright.sync_api import sync_playwright
@pytest.fixture(scope="function")
def page():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        yield page
        browser.close()
# 在你的测试函数中直接使用 `def test_example(page):` 即可
```

#### **如何选择？**
| 方式 | 优点 | 适用场景 |
| :--- | :--- | :--- |
| **pytest参数化** | 简单直接，无需外部文件 | 数据量少（<10组），快速调试 |
| **JSON文件驱动** | 数据代码分离，结构灵活，易于扩展 | 企业项目，数据量大或经常变动 |
| **CSV文件驱动** | 可用Excel编辑，对测试人员友好 | 需要业务/测试团队频繁维护数据的协作场景 |

**核心思想**：无论选择哪种方式，都是为了将**测试数据**从**测试逻辑**中抽离出来，让一组测试代码能够被多组数据复用，从而大幅提升脚本的简洁性、可维护性和扩展性。