# 一个简单的感知函数，用于接收用户输入
def perceive_from_environment():
    """
    从环境中感知信息。
    在此示例中，环境是命令行中的用户输入。
    """
    user_input = input("请输入您的指令或问题：")
    print(f"[感知模块] 接收到信息：'{user_input}'")
    return user_input

# 获取感知信息
current_observation = perceive_from_environment()

def make_decision(observation):
    """
    根据感知信息做出简单决策。
    这是一个基于规则的示例，实际中通常由复杂的AI模型完成。
    """
    print(f"[决策模块] 正在分析信息：'{observation}'")
    
    if "天气" in observation:
        decision = "调用天气查询工具"
    elif "计算" in observation:
        decision = "调用计算器工具"
    elif "结束" in observation:
        decision = "执行终止动作"
    else:
        decision = "进行通用对话回应"
    
    print(f"[决策模块] 决策结果：{decision}")
    return decision

# 基于感知做出决策
current_decision = make_decision(current_observation)

def execute_action(decision):
    """
    执行决策模块给出的指令。
    """
    print(f"[行动模块] 正在执行：{decision}")
    
    if decision == "调用天气查询工具":
        # 这里可以是一个真实的API调用
        result = "北京：晴，25℃。"
    elif decision == "调用计算器工具":
        result = "1+1=2"
    elif decision == "执行终止动作":
        result = "任务结束。"
        print(result)
        exit() # 结束程序
    else:
        result = f"我已理解您的意思：'{decision}'"
    
    print(f"[行动模块] 行动结果：{result}")
    return result

# 执行决策
action_result = execute_action(current_decision)

# 定义一个工具函数
def calculator_tool(expression):
    """一个简单的计算器工具，用于执行数学表达式（注意：实际使用中需考虑安全性）。"""
    try:
        # 警告：在生产环境中，直接使用eval是危险的，此处仅用于演示。
        result = eval(expression)
        return f"计算结果：{expression} = {result}"
    except Exception as e:
        return f"计算错误：{e}"

# 假设决策模块决定调用此工具
tool_result = calculator_tool("3 + 5 * 2")
print(tool_result) # 输出：计算结果：3 + 5 * 2 = 13