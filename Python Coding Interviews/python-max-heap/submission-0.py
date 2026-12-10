import heapq
from typing import List


def get_reverse_sorted(nums: List[int]) -> List[int]:
    
    heap = []
    for num in nums:
        heapq.heappush(heap, -1 * num)

    arr = []
    while len(heap) > 0:
        arr.append(-1 * heapq.heappop(heap))
    return arr





# do not modify below this line
print(get_reverse_sorted([1, 2, 3]))
print(get_reverse_sorted([5, 6, 4, 2, 7, 3, 1]))
print(get_reverse_sorted([5, 6, -4, 2, 4, 7, -3, -1]))
