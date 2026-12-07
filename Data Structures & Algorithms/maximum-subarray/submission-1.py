class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        """
        Here, we're using kadane's algorithm (glorified 1d DP)
        Basically we look at end subarray and we check either
        do we choose to extend or start afresh

        Runtime:
        - space: O(1) as maxending and res are just constants
        - time: O(n) as we sweep through the whole of nums doing maxs (constant)
        """
        # base case
        maxending = nums[0]
        res = nums[0]

        for i in range(1, len(nums)): # we've already done the first one.
            # either take in next guy or move on directly to next guy
            maxending = max(maxending+nums[i], nums[i])
            # don't forget to save what we have already in case we have a bad run
            # for the rest of the array
            res = max(maxending, res)

        return res



        