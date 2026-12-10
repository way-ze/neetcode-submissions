class Solution:
    def findMin(self, nums: List[int]) -> int:
        """
        Brute force solution is just min(nums). Takes O(n) time, O(1) space.

        Optimal solution uses binary search. We're essentially looking for a pivot
        """

        L = 0
        R = len(nums) - 1
        ans = 0
        while L <= R:
            M = L + (R - L) // 2
            if nums[M] < nums[0]: # nums[M] is in the "smaller" half
                ans = M
                R = M - 1 # look for a smaller candidate
            else: # M is in the "bigger" half
                L = M + 1
        return nums[ans]
