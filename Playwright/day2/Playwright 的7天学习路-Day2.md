### 📌 7种定位方式：代码示例与选择策略

**核心理念**：优先使用**接近用户视角**的定位方式（看角色、看文字），而非依赖易变的代码属性（如ID、Class）。

---

#### **1. get_by_role (最推荐)**
*   **依据**：按元素的**语义角色**定位，如按钮(button)、链接(link)。
*   **代码示例**：
    ```python
    # 定位并点击一个显示为“登录”的按钮
    page.get_by_role("button", name="登录").click()
    # 定位并点击一个显示为“关于我们”的链接
    page.get_by_role("link", name="关于我们").click()
    ```
*   **何时用**：几乎所有可交互的语义化元素。这是最稳定、代码可读性最高的方式。

#### **2. get_by_text (最直觉)**
*   **依据**：按元素**显示的文本**定位。
*   **代码示例**：
    ```python
    # 点击页面上第一个显示为“Login”的元素
    page.get_by_text("Login").click()
    # 精确匹配（不匹配“Login Now”）
    page.get_by_text("Login", exact=True).click()
    ```
*   **注意**：如果文本不唯一，用`exact=True`或`.nth(index)`。**多语言项目慎用**，因为文本会变。

#### **3. get_by_test_id (企业协作首选)**
*   **依据**：依赖开发专门为测试添加的属性，如`data-testid`。
*   **代码示例**：
    ```python
    # 前提：开发在按钮上写了 data-testid="submit-btn"
    page.get_by_test_id("submit-btn").click()
    ```
*   **优点**：极度稳定，UI任何变化都不影响。需要推动开发配合。

#### **4. & 5. get_by_placeholder / get_by_label (表单专属)**
*   **依据**：分别通过输入框的**灰字提示**和旁边的**标签文字**定位。
*   **代码示例**：
    ```python
    # 针对有placeholder的输入框
    page.get_by_placeholder("请输入手机号").fill("13800000000")
    # 针对有label的表单项
    page.get_by_label("用户名").fill("admin")
    page.get_by_label("我已阅读并同意条款").check()
    ```

#### **6. CSS选择器 (通用兜底)**
*   **依据**：通过ID、属性等选择，与前端开发常用语法一致。
*   **代码示例**：
    ```python
    page.locator("#username").fill("admin")        # ID选择器（较稳）
    page.locator("[name='password']").fill("123456") # 属性选择器
    page.locator(".btn-primary").click()           # Class选择器（易变，不推荐）
    ```

#### **7. XPath (万不得已时用)**
*   **依据**：通过元素路径定位。
*   **代码示例**：
    ```python
    # 结构复杂，可读性差，极易因页面结构调整而失效
    page.locator("//div[@class='login-form']//input[@id='username']").fill("admin")
    ```

---

### 🔁 实战对比：用推荐方法重写登录脚本
文档中将Day1的脚本从依赖CSS选择器，优化为更稳定的语义化定位：

**原写法 (依赖易变的ID和选择器)**：
```python
page.fill("#user-name", "standard_user")  # 依赖ID #user-name
page.fill("#password", "secret_sauce")     # 依赖ID #password
page.click("#login-button")                # 依赖ID #login-button
```

**推荐写法 (使用更稳定的placeholder和角色)**：
```python
page.get_by_placeholder("Username").fill("standard_user")  # 依据提示文本
page.get_by_placeholder("Password").fill("secret_sauce")   # 依据提示文本
page.get_by_role("button", name="Login").click()           # 依据角色和文本
```
**对比优势**：新写法不依赖前端具体的ID值，即使开发修改了ID，测试脚本也不会失败，更加健壮。

### 💡 关键技巧与排查思路
*   **选择多个相同元素**：用`.nth(index)`（索引从0开始）。
    ```python
    page.get_by_role("button", name="Add to cart").nth(1).click() # 点击第二个“加入购物车”按钮
    ```
*   **定位失败排查**：按顺序检查——①元素是否在`iframe`里？②是否需要滚动？③是否有弹窗遮挡？可以用`page.pause()`调试。

**总结**：编写自动化测试时，心中牢记这个优先级链：**`role/text/test_id` > `placeholder/label` > `CSS` > `XPath`**。多与开发协作推动使用`test_id`，能从根源上提升测试的稳定性。