### **POM：用代码展示的企业级自动化协作规范**

很多人学自动化是从写“脚本”开始的，但很快就会遇到维护噩梦。POM（页面对象模式）正是为了解决这个问题而生的工程实践。它不只是一种写法，更是一种让团队能够长期、高效协作的代码组织规范。

下面，我们通过具体的代码例子，来看看POM到底是什么，以及如何落地。

#### **一、 痛点 vs 解决方案：代码对比**

**1. 没有POM时（问题模式）**
你的测试用例会充斥着重复的定位和操作细节。比如，登录操作在几十个用例里都被复制粘贴。

```python
# test_case_1.py
def test_login_success(page):
    page.goto("https://www.saucedemo.com")
    page.locator("#user-name").fill("standard_user")  # 定位器1
    page.locator("#password").fill("secret_sauce")     # 定位器2
    page.locator("#login-button").click()             # 定位器3
    # ... 后续断言

# test_case_2.py (另一个地方的用例也需要登录)
def test_add_to_cart(page):
    page.goto("https://www.saucedemo.com")
    page.locator("#user-name").fill("standard_user")  # 重复的定位器1
    page.locator("#password").fill("secret_sauce")     # 重复的定位器2
    page.locator("#login-button").click()             # 重复的定位器3
    # ... 后续操作
```

**问题**：一旦前端开发将登录按钮的ID从 `#login-button` 改为 `#submit`，你就必须手动修改所有包含这个定位器的文件，极易遗漏，维护成本极高。

**2. 使用POM后（解决方案）**
POM将页面的元素和操作封装到一个独立的类中。用例只需调用这个类提供的方法。

```python
# 用例变得极其简洁
def test_login_success(page):
    login_page = LoginPage(page)           # 1. 初始化页面对象
    login_page.goto_login()                # 2. 跳转到登录页
    login_page.login("standard_user", "secret_sauce") # 3. 调用登录方法
    # ... 后续断言
```

**优势**：此时，前端元素的任何改动，你只需要去修改一个地方——`LoginPage` 类内部的定位符。所有调用 `login` 方法的用例都会自动使用新的定位符，实现“**一改全改**”。

#### **二、 企业标准实现：三层代码结构**

如何构建上述的 `LoginPage` 类？最实用、最清晰的是以下三层结构：

**第一层：BasePage (公共基类)**

> 目的：封装最通用的页面操作（如点击、输入），所有具体页面类继承它，实现代码复用。

```python
class BasePage:
    def __init__(self, page):
        self.page = page  # 传入Playwright的page对象

    # 通用方法：打开页面
    def goto(self, url):
        self.page.goto(url)
        return self  # 返回自身，支持链式调用

    # 通用方法：输入文本
    def fill(self, selector, value):
        self.page.locator(selector).fill(value)
        return self

    # 通用方法：点击元素
    def click(self, selector):
        self.page.locator(selector).click()
        return self
```

**第二层：具体页面类 (如 LoginPage)**

> 目的：**一个页面对应一个类**。**集中管理该页面的所有定位符**，并封装该页面的业务操作。

```python
class LoginPage(BasePage):  # 继承BasePage，获得通用方法
    # --- 核心：所有定位符集中声明在这里 ---
    USERNAME = "#user-name"
    PASSWORD = "#password"
    LOGIN_BTN = "#login-button"
    # ------------------------------------

    # 页面专属方法：跳转到登录页
    def goto_login(self):
        return self.goto("https://www.saucedemo.com")

    # 核心业务方法：登录操作
    # 该方法内部使用了本类中定义的定位符常量
    def login(self, username, password):
        self.fill(self.USERNAME, username)  # 使用 self.USERNAME
        self.fill(self.PASSWORD, password)   # 使用 self.PASSWORD
        self.click(self.LOGIN_BTN)           # 使用 self.LOGIN_BTN
        return self  # 登录后可能跳转到首页，返回自身或首页对象
```

**第三层：测试用例**

> 目的：**只编排业务流程和进行断言**，不涉及任何定位细节。

```python
def test_login_success(page):
    # 1. 初始化页面对象
    login_page = LoginPage(page)
    # 2. 链式调用业务方法，流程清晰
    login_page.goto_login().login("standard_user", "secret_sauce")
    
    # 3. 在用例层进行断言（断言不应写在Page类里）
    expect(page).to_have_url("https://www.saucedemo.com/inventory.html")

def test_login_failed(page):
    login_page = LoginPage(page)
    login_page.goto_login().login("locked_out_user", "secret_sauce")
    
    # 断言错误信息
    error_element = page.locator("[data-test='error']")
    expect(error_element).to_contain_text("Sorry, this user has been locked out.")
```

#### **三、 从代码到协作：关键规范**

基于上面的代码结构，团队可以形成清晰的协作边界，这也是POM作为“**协作规范**”的体现：

1. **分工明确**：
   - **初级**：负责写**用例层**的代码，像搭积木一样调用 `LoginPage.login()`, `ProductPage.add_to_cart()` 等方法。
   - **中级/骨干**：负责编写和维护**页面层**的各个类，确保提供的API稳定、易用。
   - **高级/架构**：负责设计和维护**BasePage**，制定编码规范（如如何管理等待、处理弹窗）。
2. **必须遵守的“坑”**（对应代码看）：
   - **禁止在用例中写定位器**：就像上面的用例示例，只能出现 `login_page` 这样的对象和方法调用，不能出现 `page.locator(‘#xxx’)`。这是保证维护性的铁律。
   - **页面类只做操作，不做断言**：断言是测试逻辑，属于用例层。`LoginPage` 的 `login` 方法只负责“登录”这个动作，不管登录成功还是失败。
   - **等待逻辑统一处理**：最佳的实践是将显式等待等稳定性逻辑封装在 `BasePage` 的 `click`, `fill` 等方法内部，而不是散落在各个页面或用例中。

### **总结**

通过以上代码对比和分层拆解，我们可以看到，POM通过**封装**和**分离**，将易变的**UI定位细节**隐藏到页面类中，将稳定的**业务操作逻辑**暴露给测试用例。

它的价值远不止让代码更整洁，更是定义了企业自动化项目的协作基石：

- **技术层面**：建立了可维护的三层代码结构。
- **协作层面**：划分了不同角色的工作边界。
- **管理层面**：让自动化脚本从一个“个人作品”变成了可长期迭代、多人协作的“团队资产”。

从“能跑通的脚本”到“能维护的工程”，理解和实践POM是至关重要的第一步。
