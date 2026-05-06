### **一、用AI生成断言：给你写好的断言代码**

**传统方式**：你需要自己思考并手写所有`assert`或`expect`语句。

**AI辅助方式**：将测试场景描述给AI，让它帮你生成。例如，对于登录测试，你可以给AI（如DeepSeek）发送如下Prompt：

**你的Prompt（直接复制使用）：**
```
我要测试登录功能，登录页面URL是 https://example.com/login
登录成功后跳转到 https://example.com/dashboard
用户名输入框是 #username，密码是 #password，登录按钮是 #login-btn
请帮我生成 Playwright 的断言代码，包括：
1. URL 跳转断言
2. 页面出现用户名的断言
3. 登录后 cookie 的断言
只用 Playwright Python API，不要其他框架。
```

**AI返回的示例代码（来自文档）：**
```python
from playwright.sync_api import expect

# 你的登录操作
page.fill("#username", "testuser")
page.fill("#password", "123456")
page.click("#login-btn")

# ✅ AI 帮你生成的断言
expect(page).to_have_url("https://example.com/dashboard") # 1. URL跳转断言
expect(page.get_by_text("Welcome, testuser")).to_be_visible() # 2. 欢迎语断言
page.context.cookies() # 3. 获取Cookie以供检查
```

### **二、用AI分析报错：直接得到原因和修复方案**

当遇到看不懂的报错时，将完整日志丢给AI。文档提供了两个具体场景：

**1. 报错场景：元素找不到**
- **报错信息**：`Timeout 30000ms exceeded: Cannot locate element with id: submit-btn`
- **你的Prompt**：
  ```
  Playwright 报错：Timeout 30000ms exceeded: Cannot locate element with id: submit-btn
  页面操作是：page.click("#submit-btn")
  其他定位符试过也失败，页面可能用了动态ID。
  请分析：
  1. 可能的原因
  2. 替代定位方案（至少3种）
  3. 直接给可运行的修复代码
  ```
- **AI返回的修复方案示例**（文档中提到）：
    1. 文本定位：`page.get_by_role("button", name="提交").click()`
    2. CSS属性定位：`page.click("[type='submit']")`
    3. XPath文本定位：`page.locator("//button[contains(text(),'提交')]").click()`

**2. 使用现成工具（源码包内提供）**
文档配套的 `day6_ai_helper/error_analyzer.py` 文件是一个可以直接运行的工具，其核心调用逻辑如下：
```python
from day6_ai_helper.error_analyzer import analyze_and_fix

error_log = """
Timeout 30000ms exceeded: Cannot locate element with id: submit-btn
=========================Api logging=========================
page.click("#submit-btn")
"""

# 调用分析函数（支持 deepseek 等模型）
result = analyze_and_fix(error_log, ai_api="deepseek")
print(result["fix_code"]) # 直接打印修复代码
print(result["explanation"]) # 打印原因说明
```
即使没有AI API Key，运行这个文件也能进入演示模式查看效果。

### **三、用AI生成测试用例：从需求描述到完整脚本**

这是最强大的部分。你可以把一个业务流程“叙述”给AI，让它输出可运行的测试代码框架。

**你的Prompt示例（来自文档）：**
```
请帮我生成 Playwright 测试代码，测试以下业务流程：
1. 打开电商网站 https://www.saucedemo.com
2. 使用 standard_user / secret_sauce 登录
3. 把第一个商品加入购物车
4. 进入购物车页面
5. 点击结算按钮
6. 填写表单：FirstName=John, LastName=Doe, Zip=12345
7. 点击 Continue
8. 验证总价是否正确（总价=商品价格+运费）
要求：
- 使用 Playwright Python
- 每个步骤有注释
- 包含合理的等待和断言
```

**你将得到什么？**
AI会根据你的描述，生成一个包含**完整操作步骤、定位符、等待逻辑和断言**的Python函数（`test_e2e_purchase`）。你拿到后，只需替换其中的URL、账户信息和商品选择逻辑，就可以快速应用到自己的项目中。文档中提供了该函数完整的代码，由于较长，这里概括其核心结构：
1.  打开浏览器，访问网站，并断言标题。
2.  定位元素并完成登录操作，断言URL跳转。
3.  获取第一个商品的价格文本，并转换为数值。
4.  点击“加入购物车”按钮，断言购物车角标数量。
5.  进入购物车，断言URL。
6.  点击结算，填写表单，继续。
7.  在最终页面，定位总价元素，提取数值，并与预期总价（商品价格+固定运费）进行断言。

**总结：** 你不必从头开始写代码。只需用清晰的描述告诉AI“你要测什么”，它就能给你一个高质量的起点。你可以在这个基础上修改、调试和优化，效率远超从零开始。