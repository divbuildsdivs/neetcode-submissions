from collections import defaultdict
from typing import List, Dict


def count_chars(s: str) -> Dict[str, int]:
    hmap = defaultdict(int)
    for c in s:
        hmap[c] += 1
    return hmap


def nested_list_to_dict(nums: List[List[int]]) -> Dict[int, List[int]]:
    hmap = defaultdict(list)
    # key = 0
    for arr in nums:
        for i in range(1, len(arr)):
            hmap[arr[0]].append(arr[i])
    return hmap


# do not modify below this line
print(count_chars("hello"))
print(count_chars("helloworld"))
print(count_chars("areallylongstringwhyareyoureadingthishahalol"))

print(nested_list_to_dict([[1, 2, 3], [4, 5, 6], [1, 4]]))
print(nested_list_to_dict([[1, 2, 3, 4], [4, 5, 6, 7], [1, 4, 5, 6]]))
print(nested_list_to_dict([[5, 2, 3, 4, 5], [4, 5, 6, 7, 8], [5, 6, 7, 8, 9]]))
print(nested_list_to_dict([[3, 2, 3, 4, 5], [4, 5, 6, 7, 8], [5, 6, 7, 8]]))
