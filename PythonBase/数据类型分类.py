# 数据类型的变与不变是针对内存地址来说的,不是说表面上的内存地址,新内存地址就是新的对象
# 字符串 - 不可变
s = "hello"
print("字符串对象内容修改前的内容 {}".format(s))
print("字符串对象内容修改前的内存地址 {}".format(id(s))) 
s = s + "python!"
print("字符串对象内容修改后的内容 {}".format(s))
print("字符串对象内容修改后的内存地址 {}".format(id(s)))

# 元组  不可变
tul = (1, 2, 3)
print("元组对象内容修改前的内容 {}".format(tul))
print("元组对象内容修改前的内存地址 {}".format(id(tul))) 
# 元素不能增删改 只能通过转换列表来实现 那已经不是原来的数据量


# 数值类型 int 不可变
a = 18
# print(type(a))
print("整形对象内容修改前的内容 {}".format(a))
print("整形对象内容修改前的内存地址 {}".format(id(a)))
a = a + 10
print("整形对象内容修改后的内容 {}".format(a))
print("整形对象内容修改后的内存地址 {}".format(id(a)))

import math
# 数值类型 float 不可变
b = math.pi 
# print(type(b))
print("浮点对象内容修改前的内容 {}".format(b))
print("浮点对象内容修改前的内存地址 {}".format(id(b)))
b = b + 10
print("浮点对象内容修改后的内容 {}".format(b))
print("浮点对象内容修改后的内存地址 {}".format(id(b)))


# 数值类型 complex 不可变
c = 1 + 2j
# print(type(c))
print("复数对象内容修改前的内容 {}".format(c))
print("复数对象内容修改前的内存地址 {}".format(id(c)))
c = c + 10
print("复数对象内容修改后的内容 {}".format(c))
print("复数对象内容修改后的内存地址 {}".format(id(c)))


# 数值类型 bool 不可变
d = True
# print(type(d))
print("布尔对象内容修改前的内容 {}".format(d))
print("布尔对象内容修改前的内存地址 {}".format(id(d)))
d = d + 10
print("布尔对象内容修改后的内容 {}".format(d))
print("布尔对象内容修改后的内存地址 {}".format(id(d)))



# 列表  可变 无序可重复
lst = [1, 2, 3]
print("列表对象内容修改前的内容 {}".format(lst))
print("列表对象内容修改前的内存地址 {}".format(id(lst))) 
lst.append(4) 
print("列表对象内容修改后的内容 {}".format(lst))
print("列表对象内容修改后的内存地址 {}".format(id(lst)))


# 字典 可变
dict1 = {"name":"张三","age":18}
print("字典对象内容修改前的内容 {}".format(dict1))
print("字典对象内容修改前的内存地址 {}".format(id(dict1))) 
dict1.update({"gender": "男","address": "北京市"})
print("字典对象内容修改后的内容 {}".format(dict1))
print("字典对象内容修改后的内存地址 {}".format(id(dict1)))


# 集合  可变 有序不可重复
set1 = {1, 2, 3}
print("集合对象内容修改前的内容 {}".format(set1))
print("集合对象内容修改前的内存地址 {}".format(id(set1)))
set1.add(4)  
print("集合对象内容修改后的内容 {}".format(set1))
print("集合对象内容修改后的内存地址 {}".format(id(set1)))
