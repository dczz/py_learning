import json
import sys
from typing import List, Any, Tuple, NamedTuple


def iter_arr(arr_params: List[Any]):
    for e in arr_params:
        print(e)


def arr_sum(arr_params: List[int]) -> int:
    total = 0
    for e in arr_params:
        total = total + e
    return total


def list_sample():
    items = [1, 2, 3, 4, 5]
    iter_arr(items)
    arr_sum(items)



def dict_sample():
    dict_data = {
        'a': 1,
        'b': 2,
        'c': 3,
    }
    for key in dict_data:
        print(key + ":" + str(dict_data[key]))

    for key, value in dict_data.items():
        print(key + ":" + str(value))


def logic_sample():
    if True:
        print(f"我来测试一下if")
    i = 0
    while i < 10:
        i += 1
        print(f"再wile里输出了{i}次")
        if i % 2 == 0:
            print(f"我是偶数{i}")
        else:
            print(f'我是奇数{i}')

def json_to_obj():
    json_data = {
        'a': 1,
        'b': 2,
    }
    print(f"json_data is {type(json_data)}")

    json_str = json.dumps(json_data)

    print(f"json_str is {type(json_str)}")

    f = Foo(a=1, b=2)

    print(f"f is {type(f)}")

    fdict = f._asdict()

    print(f"fdict is {type(fdict)}")

    json_dict = json.loads(json_str)

    print(f"json_obj is {type(json_dict)}")

    print(f"{json.dumps(obj=fdict, indent=4)}")
    print(f"{json_dict}")
    arr = [
        {"a": 1, "b": 2},
    ]
    print(f"arr is {type(arr)}")
    with open("../day_01/test.txt", "w") as f:
        json_str_for_f = json.dump(arr, indent=4,fp=f)
        print(f"what is {type(json_str_for_f)}")

    with open("../day_01/test.txt", "r") as f:
        foo_arr = json.load(fp=f,object_hook=to_foo)
        print(f"foo_arr is {type(foo_arr)}")
        for e in foo_arr:
            print(e)


def to_foo(data:dict[str, Any]):
    return Foo(a=data['a'], b=data['b'])

class Foo(NamedTuple):
    a:int
    b:int


if __name__ == '__main__':
    json_to_obj()
