# With sorting using max heap
import heapq

class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        heapq.heapify(nums)
        # need minheap as we pop the smallest elements off
        # leaving the kth largest elements left
        while len(nums) > k:
            heapq.heappop(nums)
        return nums[0]


    """
    Even cheekier, we can just skip the heap entirely:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        nums.sort()
        return nums[len(nums)-k]

    """

"""
Complexity:
- Time: O(nlogn) worst case as we needed O(n) for the heapify and the while loop runs worst case n times (if k was 1 for example). Peeking takes constant time
- Space: O(n) for heapify
"""