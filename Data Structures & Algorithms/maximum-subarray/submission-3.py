class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        # idea: kadane's algorithm
        # as soon as the subsum becomes smaller than one, reset
        best_subsum = nums[0]
        subsum = 0
        for num in nums:
            # print(f"subsum = {subsum}, num = {num}")
            if subsum < 0:
                subsum = 0
            subsum  += num
            best_subsum = max(best_subsum, subsum)
        return best_subsum
