def insertion_sort(lst):
    """插入排序"""
    result = lst.copy()
    n = len(result)
    
    for i in range(1, n):
        # 取出当前要插入的数
        key = result[i]
        j = i - 1
        
        # 前面的数比key大,就往后挪
        while j >= 0 and result[j] > key:
            result[j + 1] = result[j]
            j -= 1
        
        # 找到位置,插入
        result[j + 1] = key
        
        print(f"第{i}轮(插入{key}): {result}")
    
    return result


# 测试
lst = [5, 3, 8, 1, 9]
print(f"排序前: {lst}")
result = insertion_sort(lst)
print(f"排序后: {result}")
