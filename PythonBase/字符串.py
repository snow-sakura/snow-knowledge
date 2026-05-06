# 写一段程序，删除字符串a中包含的字符串b，举例 输入a = “asdw”,b = “sd” 返回 字符串 “aw”，并且测试这个程序。
a = 'asdw'
b = 'sd'

lst = list(a)
print(lst)
del lst[1:3]
s = ''.join(lst)
print( s)

s1 = a[0]+a[3]
print(s1)


# 写一个方法，把字符串转为数字，比如str=”1234”，变成int1234。并且测试这个程序。
# str = '1234'

# 直接使用字符串强制转换

# s1 = int(str)
# print(s1)
# print(type(s1))

# 使用方法转换
# 定义一个方法实现字符串转换 int
# 方法1: 直接使用内置函数(推荐)
s = '1234'
# num = int(s)
# print(num)        # 1234
# print(type(num))  # <class 'int'>


# 方法2: 自定义转换方法(手动实现)
def str_to_int(s):
    """
    将字符串转换为整数(不使用int()内置函数)
    :param s: 数字字符串
    :return: 整数
    """
    # if not s:
    #     raise ValueError("空字符串")
    if len(s) == 0:
    	raise ValueError(f"'{s}' 字符串为空字符串")



    # 处理负号
    negative = False
    if s[0] == '-':
        negative = True
        s = s[1:]



    # 验证是否为纯数字
    if not s.isdigit():
        raise ValueError(f"'{s}' 不是有效的数字字符串")
    
    # 逐位转换
    result = 0
    for char in s:
        # 字符 '0'-'9' 对应的 ASCII 码是 48-57
        digit = ord(char) - ord('0')
        result = result * 10 + digit
    
    return -result if negative else result


# 测试
if __name__ == '__main__':
    # 测试用例
    test_cases = [
        ('1234', 1234),
        ('0', 0),
        ('-567', -567),
        ('999', 999),
        ('1', 1),
    ]
    
    print("=" * 40)
    print("自定义 str_to_int 方法测试:")
    print("=" * 40)
    
    for input_str, expected in test_cases:
        try:
            result = str_to_int(input_str)
            status = "✅" if result == expected else "❌"
            print(f"{status} str_to_int('{input_str}') = {result} (期望: {expected})")
        except Exception as e:
            print(f"❌ str_to_int('{input_str}') 异常: {e}")
    
    # 测试异常情况
    print("\n异常测试:")
    error_cases = ['abc', '', '12.5', '12a']
    for case in error_cases:
        try:
            str_to_int(case)
            print(f"❌ '{case}' 应该抛出异常")
        except ValueError as e:
            print(f"✅ '{case}' 正确捕获异常: {e}")
