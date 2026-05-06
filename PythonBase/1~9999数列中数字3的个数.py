# 计算1~9999数列中数字3出现的次数（可用递推方法）
def count_digit_3(n):
    """
    计算1~n中数字3出现的次数
    :param n: 上限
    :return: 数字3出现的总次数
    """
    count = 0
    
    for i in range(1, n + 1):
        num = i
        # 逐位检查每一位是否是3
        while num > 0:
            if num % 10 == 3:  # 取最后一位,判断是否是3
                count += 1
            num //= 10  # 去掉最后一位
    
    return count


# 测试
result = count_digit_3(9999)
print(f"1~9999中数字3出现的次数: {result}")

