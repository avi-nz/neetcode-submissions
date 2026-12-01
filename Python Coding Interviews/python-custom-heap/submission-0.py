import heapq
from typing import List


def get_reverse_sorted(nums: List[int]) -> List[int]:
    max_heap = []
    result = []

    for num in nums:
        num_pair = (-num, num)
        heapq.heappush(max_heap, num_pair)
    
    while max_heap:
        num_pair = heapq.heappop(max_heap)
        orginal_num = num_pair[1]
        result.append(orginal_num)
    
    return result



# do not modify below this line
print(get_reverse_sorted([1, 2, 3]))
print(get_reverse_sorted([5, 6, 4, 2, 7, 3, 1]))
print(get_reverse_sorted([5, 6, -4, 2, 4, 7, -3, -1]))
