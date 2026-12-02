from typing import List

def read_integers() -> List[int]:
    input_string = input()
    res_str = input_string.split(",")
    res = [int(num) for num in res_str]
    return res

# do not modify the code below
print(read_integers())
print(read_integers())
print(read_integers())
