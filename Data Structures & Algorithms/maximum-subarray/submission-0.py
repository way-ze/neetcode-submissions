class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        """
        Here, we're using kadane's algorithm (glorified 1d DP)
        Basically we look at end subarray and we check either
        do we choose to extend or start afresh

        """

        maxending = nums[0]
        res = nums[0]

        for i in range(1, len(nums)):
            # either take in next guy or move on directlly to next guy
            maxending = max(maxending+nums[i], nums[i])
            res = max(maxending, res)

        return res



        