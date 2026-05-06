# snow-knowledge
知识库：knowledge base / knowledge repository
# Robot Framework 详解

## 1. 什么是 Robot Framework？

**Robot Framework** 是一个通用的**开源自动化测试框架**，采用**关键字驱动**（Keyword-Driven）的测试方法。它使用简单易读的**表格语法**（基于纯文本或HTML）编写测试用例，并支持通过扩展库来实现各种类型的自动化，如：

- Web 自动化（SeleniumLibrary）
- API 自动化（RequestsLibrary）
- 移动应用自动化（AppiumLibrary）
- 数据库测试（DatabaseLibrary）
- 桌面应用自动化（AutoItLibrary）等

它非常适合**验收测试**（Acceptance Testing）和**验收测试驱动开发**（ATDD）。

---

## 2. 核心特点

| 特点 | 说明 |
|------|------|
| **关键字驱动** | 测试用例由业务层面的关键字组成，底层实现可以被封装。 |
| **可读性强** | 使用自然语言（支持中文关键字），非技术人员也能理解。 |
| **跨平台** | 基于Python，可在Windows、macOS、Linux上运行。 |
| **丰富的库生态** | 官方和社区提供了大量现成的测试库。 |
| **清晰的报告** | 自动生成HTML格式的测试报告和日志。 |
| **数据驱动** | 支持通过模板和测试数据重复执行相同逻辑。 |
| **并行执行** | 可通过pabot等工具实现并行测试。 |

---

## 3. 架构与工作流程

```
┌─────────────┐     ┌─────────────────┐     ┌──────────────┐
│ 测试数据     │────▶│ Robot Framework │────▶│ 测试库       │
│ (.robot)    │     │ (解析器+运行器)   │     │ (如Selenium) │
└─────────────┘     └─────────────────┘     └──────────────┘
                            │
                            ▼
                    ┌─────────────┐
                    │ 报告 & 日志  │
                    │ log.html    │
                    │ report.html │
                    └─────────────┘
```

1. **测试数据**：`.robot` 文件中的测试用例、关键字、变量。
2. **框架核心**：解析测试数据，调用对应测试库关键字。
3. **测试库**：提供实际操作的具体实现（底层可以是Python、Java等）。
4. **输出**：生成XML输出，并转换为人易读的HTML报告。

---

## 4. 环境安装（Python环境为例）

### 4.1 安装Python
确保Python 3.6+已安装。

### 4.2 安装Robot Framework
```bash
pip install robotframework
```

### 4.3 安装常用库（以Web自动化为例）
```bash
pip install robotframework-seleniumlibrary
```
还需要下载对应浏览器的WebDriver（如 chromedriver）并放到PATH中。

### 4.4 验证安装
```bash
robot --version
# 输出类似：Robot Framework 6.1.1 (Python 3.11.0 on win32)
```

---

## 5. 第一个测试示例

创建一个文件 `login_test.robot`（扩展名必须是 `.robot` 或 `.txt`）。

```robotframework
*** Settings ***
Documentation    简单的登录功能测试示例
Library          SeleniumLibrary

*** Variables ***
${URL}           https://example.com/login
${BROWSER}       chrome
${VALID_USER}    admin
${VALID_PWD}     password123

*** Test Cases ***
成功登录系统
    [Documentation]    使用有效用户名和密码登录
    Open Browser    ${URL}    ${BROWSER}
    Input Text      id=username    ${VALID_USER}
    Input Password  name=password  ${VALID_PWD}
    Click Button    //button[@type='submit']
    Wait Until Page Contains    Welcome, admin
    [Teardown]      Close Browser
```

### 执行用例
在命令行中进入文件所在目录：
```bash
robot login_test.robot
```
执行后生成 `report.html`、`log.html`、`output.xml` 三个文件。

---

## 6. 语法详解

### 6.1 测试用例结构

一个 `.robot` 文件由多个区块组成，每个区块以 `*** 区块名 ***` 标识：

| 区块 | 作用 |
|------|------|
| `*** Settings ***` | 导入库、资源文件、定义元数据（文档、标签） |
| `*** Variables ***` | 定义全局变量（标量`${var}`、列表`@{list}`、字典`&{dict}`） |
| `*** Test Cases ***` | 编写具体的测试用例 |
| `*** Keywords ***` | 自定义关键字（可复用） |

### 6.2 变量类型

```robotframework
*** Variables ***
${NAME}         Robot          # 字符串
${COUNT}        42             # 数字
@{COLORS}       red    green   blue      # 列表
&{USER}         name=Alice   age=30      # 字典
```

使用变量：
```robotframework
Log    ${NAME}
Log Many    @{COLORS}
Log    &{USER}[name]
```

### 6.3 关键字调用

Robot Framework 有两种关键字：
- **库关键字**：由导入的库提供，如 `Open Browser`、`Input Text`。
- **用户关键字**：在 `*** Keywords ***` 中自定义。

示例——用户自定义关键字：
```robotframework
*** Keywords ***
登录系统
    [Arguments]    ${username}    ${password}
    Input Text    id=username    ${username}
    Input Password    name=password    ${password}
    Click Button    submit

*** Test Cases ***
使用自定义关键字
    登录系统    admin    password123
```

### 6.4 控制结构

Robot Framework 原生支持简单的控制流（从 RF 4.0 开始内置了 IF/ELSE、FOR 循环）。

#### IF/ELSE
```robotframework
${result}    Evaluate    10 % 2
IF    ${result} == 0
    Log    Even number
ELSE
    Log    Odd number
END
```

#### FOR 循环
```robotframework
FOR    ${color}    IN    @{COLORS}
    Log    Current color is ${color}
END
```

#### 带索引的循环
```robotframework
FOR    ${index}    ${value}    IN ENUMERATE    @{ITEMS}
    Log    Index ${index} has value ${value}
END
```

### 6.5 断言（检查点）

使用 `Should Be Equal`、`Should Contain`、`Should Be True` 等内置关键字：

```robotframework
${title}    Get Title
Should Contain    ${title}    Example Domain
Should Be Equal    ${result}    expected_value
Should Be True    ${count} > 0
```

### 6.6 测试夹具（Setup/Teardown）

```robotframework
*** Settings ***
Test Setup       Open Browser    ${URL}    chrome
Test Teardown    Close Browser

*** Test Cases ***
用例1
    # 这里无需再次打开浏览器，执行完会自动关闭
    Log    Testing...
```

也可以为整个测试套件指定 Suite Setup / Suite Teardown。

---

## 7. 数据驱动测试

使用 `[Template]` 可以让同一个测试用例运行多组数据：

```robotframework
*** Test Cases ***
验证无效登录    [Template]    无效登录尝试
    username1    wrongpwd
    invalid      pass
    admin        ❌

*** Keywords ***
无效登录尝试
    [Arguments]    ${user}    ${pwd}
    Input Text    username    ${user}
    Input Password    password    ${pwd}
    Click Button    login
    Wait Until Page Contains    Login failed
```

另一种方式：使用 `Test Template` 在 Settings 中定义：
```robotframework
*** Settings ***
Test Template    无效登录尝试

*** Test Cases ***
场景A    user1    badpwd
场景B    user2    badpwd2
```

---

## 8. 测试库开发（扩展）

如果现有库不满足需求，可以用 Python 编写自定义库。

### 8.1 简单示例：自定义库 `MyLib.py`

```python
from robot.api.deco import keyword

class MyLib:
    @keyword(name="计算两个数的和")
    def add_numbers(self, a, b):
        return a + b

    @keyword("当前时间戳")
    def get_timestamp(self):
        import time
        return time.time()
```

### 8.2 在 RobotFramework 中使用

```robotframework
*** Settings ***
Library    MyLib.py

*** Test Cases ***
测试自定义关键字
    ${sum}    计算两个数的和    10    20
    Should Be Equal As Integers    ${sum}    30
    ${ts}    Get Timestamp
    Log    Timestamp: ${ts}
```

---

## 9. 与 SeleniumLibrary 做 Web 自动化

更完整的例子（包含等待、元素检查、截图）：

```robotframework
*** Settings ***
Library    SeleniumLibrary
Suite Setup    Open Browser    https://www.google.com    chrome
Suite Teardown    Close All Browsers

*** Variables ***
${SEARCH_TERM}    Robot Framework

*** Test Cases ***
搜索 Robot Framework
    Input Text    name=q    ${SEARCH_TERM}
    Click Button  name=btnK
    Wait Until Page Contains    Robot Framework
    Capture Page Screenshot    search_result.png
    ${title}    Get Title
    Should Contain    ${title}    Robot Framework
```

---

## 10. 命令行执行与报告

### 常用命令选项
```bash
# 执行单个文件
robot test.robot

# 执行目录下所有用例
robot tests/

# 带标签筛选（只运行 smoke 标签的用例）
robot --include smoke tests/

# 排除某些标签
robot --exclude slow tests/

# 设置输出目录
robot -d results test.robot

# 指定测试用例名称
robot --test "成功登录系统" login_test.robot
```

### 报告解读
- **report.html**：概览测试执行结果（通过/失败数、耗时、失败详情）。
- **log.html**：详细日志，包含每个关键字执行步骤、截图等。
- **output.xml**：机器可读的原始数据，供CI工具使用（如Jenkins插件）。

---

## 11. 最佳实践建议

1. **分层设计**：
   - 用例层：只描述业务步骤。
   - 流程层：组合底层关键字（如“登录系统”）。
   - 元素层：存放定位器（可用变量或资源文件）。
2. **使用资源文件**：共享公共关键字和变量。
   ```robotframework
   *** Settings ***
   Resource    common_keywords.robot
   Resource    ../config/variables.robot
   ```
3. **命名规范**：关键字使用动词+名词（英文或中文），如 `Click Login Button`。
4. **等待策略**：少用 `Sleep`，多用 `Wait Until Element Is Visible`、`Wait For Condition`。
5. **失败截图**：在 Teardown 中判断用例状态并截图（SeleniumLibrary 的 `Register Keyword To Run On Failure` 可自动实现）。
6. **版本管理**：将测试代码与产品代码一同纳入Git管理。

---

## 12. 常见问题与解决

| 问题 | 可能原因 | 解决方法 |
|------|----------|----------|
| `No keyword with name 'Open Browser' found.` | 未导入 SeleniumLibrary | `*** Settings ***` 中加入 `Library    SeleniumLibrary` |
| 元素找不到 | 动态加载慢或frame未切换 | 增加 `Wait Until ...` 或切换进入frame |
| 中文乱码 | 编码问题 | 确保文件保存为 UTF-8，加 `*** Comments ***` 无影响 |
| 浏览器驱动未找到 | webdriver不在PATH | 指定驱动路径：`${options}=    Create Dictionary    executable_path=${path}` |

---

## 13. 扩展阅读与资源

- **官方文档**：[https://robotframework.org/](https://robotframework.org/)
- **标准库列表**：[https://github.com/robotframework/robotframework#libraries](https://github.com/robotframework/robotframework#libraries)
- **RIDE**：Robot Framework IDE（基于wxPython的工具）
- **VSCode插件**：Robot Framework Language Server（推荐）
- **CI集成**：Jenkins + Robot Plugin / GitLab CI / GitHub Actions

---

## 14. 总结

Robot Framework 是一款成熟、易上手、可扩展的自动化测试框架，特别适合团队协作和ATDD流程。通过关键字驱动和丰富的库生态，你可以从简单的Web冒烟测试扩展到复杂的分布式系统验证。其清晰的报告和日志能快速定位缺陷，是测试工程师和开发者的有力助手。

