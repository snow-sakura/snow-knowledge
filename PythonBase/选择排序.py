# def selection_sort(lst):
#     """选择排序"""
#     result = lst.copy()  # 创建副本
#     n = len(result) # 控制轮数
    
#     for i in range(n - 1): # 控制次数
#         # 假设当前位置就是最小值
#         min_index = i
        
#         # 在剩下的元素中找最小值
#         for j in range(i + 1, n):
#             if result[j] < result[min_index]:
#                 min_index = j
        
#         # 如果找到更小的,就交换
#         if min_index != i:
#             result[i], result[min_index] = result[min_index], result[i]
        
#         print(f"第{i + 1}轮: {result}")
    
#     return result


# # 测试
# lst = [3, 1, 7, 12, 9, 10]
# print(f"排序前: {lst}")
# result = selection_sort(lst)
# print(f"排序后: {result}")

def selection_sort(lst):
    """选择排序"""
    result = lst.copy()
    n = len(result)
    
    for i in range(n - 1):
        min_index = i
        for j in range(i + 1, n):
            if result[j] < result[min_index]:
                min_index = j
        
        if min_index != i:
            result[i], result[min_index] = result[min_index], result[i]
    
    return result


# ==================== 简单验证方法 ====================

# 方法1: 和内置sorted()对比
test_lists = [
    [5, 3, 8, 1, 9],
    [1, 2, 3, 4, 5],
    [5, 4, 3, 2, 1],
    [],
    [42],
    [3, 1, 4, 1, 5, 9, 2, 6],
]

print("验证选择排序:")
for lst in test_lists:
    my_result = selection_sort(lst)
    expected = sorted(lst)  # Python内置排序
    
    if my_result == expected:
        print(f"✓ {lst} → {my_result}")
    else:
        print(f"✗ {lst}")
        print(f"  我的结果:   {my_result}")
        print(f"  期望结果:   {expected}")
