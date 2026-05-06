# # 给定列表
# lst = [3, 1, 7, 12, 9, 10]
# # 获取列表长度
# n = len(lst)

# # 外层循环:控制轮数,需要 n-1 轮
# for i in range(n - 1):
# # 内层循环:每轮比较的次数,每轮结束后最大的数会"冒泡"到末尾
# # 第 i 轮只需要比较前 n-1-i 个元素
#  for j in range(n - 1 - i):
#         # 如果前面的数比后面的数大,就交换
#         if lst[j] > lst[j + 1]:
#             lst[j], lst[j + 1] = lst[j + 1], lst[j]
    
#     # 打印每轮的结果(方便理解)
#  print(f"第{i + 1}轮: {lst}")

# print(f"最终结果: {lst}")
def bubble_sort(lst):
    """
    冒泡排序实现
    :param lst: 待排序的列表
    :return: 排序后的新列表(不修改原列表)
    """
    # 创建副本,避免修改原列表
    result = lst.copy()
    n = len(result) # 控制轮数
    
    for i in range(n - 1): # 控制次数
        swapped = False
        
        for j in range(n - 1 - i):
            if result[j] > result[j + 1]:
                result[j], result[j + 1] = result[j + 1], result[j]
                swapped = True
        
        # 如果没有交换,说明已经有序
        if not swapped:
            break
    
    return result


# ==================== 测试用例 ====================
def test_bubble_sort():
    """测试冒泡排序的各种情况"""
    
    # 测试用例1:普通无序列表
    print("测试1: 普通无序列表")
    lst1 = [3, 1, 7, 12, 9, 10]
    result1 = bubble_sort(lst1)
    print(f"输入: {lst1}")
    print(f"输出: {result1}")
    print(f"预期: [1, 3, 7, 9, 10, 12]")
    assert result1 == [1, 3, 7, 9, 10, 12], "测试1失败!"
    assert lst1 == [3, 1, 7, 12, 9, 10], "原列表被修改了!"  # 确保不修改原列表
    print("✓ 测试1通过\n")
    
    # 测试用例2:已经有序的列表
    print("测试2: 已经有序的列表")
    lst2 = [1, 2, 3, 4, 5]
    result2 = bubble_sort(lst2)
    print(f"输入: {lst2}")
    print(f"输出: {result2}")
    assert result2 == [1, 2, 3, 4, 5], "测试2失败!"
    print("✓ 测试2通过\n")
    
    # 测试用例3:逆序列表
    print("测试3: 逆序列表")
    lst3 = [5, 4, 3, 2, 1]
    result3 = bubble_sort(lst3)
    print(f"输入: {lst3}")
    print(f"输出: {result3}")
    assert result3 == [1, 2, 3, 4, 5], "测试3失败!"
    print("✓ 测试3通过\n")
    
    # 测试用例4:只有一个元素
    print("测试4: 只有一个元素")
    lst4 = [42]
    result4 = bubble_sort(lst4)
    print(f"输入: {lst4}")
    print(f"输出: {result4}")
    assert result4 == [42], "测试4失败!"
    print("✓ 测试4通过\n")
    
    # 测试用例5:空列表
    print("测试5: 空列表")
    lst5 = []
    result5 = bubble_sort(lst5)
    print(f"输入: {lst5}")
    print(f"输出: {result5}")
    assert result5 == [], "测试5失败!"
    print("✓ 测试5通过\n")
    
    # 测试用例6:有重复元素
    print("测试6: 有重复元素")
    lst6 = [3, 1, 4, 1, 5, 9, 2, 6, 5, 3]
    result6 = bubble_sort(lst6)
    print(f"输入: {lst6}")
    print(f"输出: {result6}")
    assert result6 == [1, 1, 2, 3, 3, 4, 5, 5, 6, 9], "测试6失败!"
    print("✓ 测试6通过\n")
    
    # 测试用例7:有负数
    print("测试7: 包含负数")
    lst7 = [-3, 5, -1, 0, 8, -7, 2]
    result7 = bubble_sort(lst7)
    print(f"输入: {lst7}")
    print(f"输出: {result7}")
    assert result7 == [-7, -3, -1, 0, 2, 5, 8], "测试7失败!"
    print("✓ 测试7通过\n")
    
    # 测试用例8:所有元素相同
    print("测试8: 所有元素相同")
    lst8 = [5, 5, 5, 5, 5]
    result8 = bubble_sort(lst8)
    print(f"输入: {lst8}")
    print(f"输出: {result8}")
    assert result8 == [5, 5, 5, 5, 5], "测试8失败!"
    print("✓ 测试8通过\n")
    
    # 测试用例9:两个元素
    print("测试9: 只有两个元素")
    lst9 = [2, 1]
    result9 = bubble_sort(lst9)
    print(f"输入: {lst9}")
    print(f"输出: {result9}")
    assert result9 == [1, 2], "测试9失败!"
    print("✓ 测试9通过\n")
    
    print("=" * 50)
    print("所有测试用例都通过了! ✓")


# 运行测试
if __name__ == "__main__":
    test_bubble_sort()
