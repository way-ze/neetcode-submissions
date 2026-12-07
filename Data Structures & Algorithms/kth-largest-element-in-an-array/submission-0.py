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

        