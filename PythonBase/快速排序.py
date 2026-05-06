def quick_sort_verbose(lst, depth=0):
    """
    快速排序(带详细输出)
    :param lst: 待排序列表
    :param depth: 递归深度(用于缩进显示)
    :return: 排序后的列表
    """
    indent = "  " * depth  # 根据递归深度添加缩进
    
    # 基线条件
    if len(lst) <= 1:
        print(f"{indent}列表 {lst} 长度为{len(lst)},无需排序")
        return lst
    
    # 选基准
    pivot = lst[len(lst) // 2]
    print(f"{indent}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")
    print(f"{indent}当前列表: {lst}")
    print(f"{indent}选择基准: {pivot}")
    
    # 分成三部分
    left = [x for x in lst if x < pivot]
    middle = [x for x in lst if x == pivot]
    right = [x for x in lst if x > pivot]
    
    print(f"{indent}比{pivot}小的: {left}")
    print(f"{indent}等于{pivot}的: {middle}")
    print(f"{indent}比{pivot}大的: {right}")
    
    # 递归排序左右两部分
    print(f"{indent}→ 递归处理左边: {left}")
    sorted_left = quick_sort_verbose(left, depth + 1)
    
    print(f"{indent}→ 递归处理右边: {right}")
    sorted_right = quick_sort_verbose(right, depth + 1)
    
    # 合并结果
    result = sorted_left + middle + sorted_right
    print(f"{indent}合并结果: {sorted_left} + {middle} + {sorted_right} = {result}")
    print(f"{indent}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")
    
    return result


# ==================== 测试 ====================
if __name__ == "__main__":
    lst = [3, 1, 7, 12, 9, 10]
    print("=" * 60)
    print(f"原始列表: {lst}")
    print("=" * 60)
    result = quick_sort_verbose(lst)
    print("=" * 60)
    print(f"最终结果: {result}")
    print("=" * 60)
