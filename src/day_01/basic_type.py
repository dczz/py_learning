count = 123  # 整形 数字类型 不可变
print(count)

float_value = 123.0  # float 数字类型 不可变
print(float_value)

is_true = True  # bool 数字类型 不可变
is_false = False  # bool 数字类型 不可变
print(is_true)
print(is_false)

# complex_value = 看不懂,后续学习
name = '字符串'  # 字符串 不可变
print(name)

# List 操作
list_value = [1, '二', False, 1.0]  # list 可变
list_value_2 = [2, '三', True, 5.0]  # list 可变
print(list_value)
print(list_value[0])
print(list_value[1])
list_value[0] = True
print(list_value)
print(list_value[1:3])
print(list_value[2:])
print(list_value + list_value_2)

# mypy 静态检查工具
from typing import List
from typing import Any

list_value_3: list[Any] = [2, '三', True, 5.0]  # list 可变
list_value_3[0] = []  #
print(list_value_3)
list_value_3[0] = [123, True]
print(list_value_3)

list_value_4: List[int] = [1, 2, 3, 4, 6, 7, 8, 9, 10, 11, 12]

list_value_4[0] = 5

print(list_value_4)
for e in list_value_4:
    print(e)

list_value_4.append(10)
print(list_value_4)
list_value_4.remove(10)
print(list_value_4)

""" 危险的代码,不抛出异常,得到错误的数据
for e in list_value_4:
    if e % 2 == 0:
        print(str(e) + '被删除了')
        list_value_4.remove(e)
"""
# 推荐操作
list_value_4 = [e for e in list_value_4 if e % 2 != 0]

print(list_value_4)
print(list_value_4[3:])
print(f"{list_value_4=}")
del list_value_4[2:]
print(f"{list_value_4=}")
del list_value_4[1:3]
print(f"{list_value_4=}")

if __name__ == '__main__':
    pass
