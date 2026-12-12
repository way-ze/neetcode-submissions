class Solution:
    def rob(self, nums: List[int]) -> int:
        
        memo = {}
        n = len(nums)

        def dfs(i: int, robbed_0: bool) -> int:
            # robbed_0 stands for whether we robbed the first house or not
            # if robbed_0 is true, then we are not allowed to rob the last house
            # idea: max money if we consider the subset nums[i:]
            if i >= n:
                return 0
            
            if i == n-1 and robbed_0 == True: # we are at the last one
                return 0

            if (i, robbed_0) in memo:
                return memo[(i, robbed_0)]

            # we either decide to rob current one
            # and the next next one

            # Why i == 0 or robbed_0?
            # robbed_0 means we robbed the 0th house
            # so if robbed_0 is false, then it will force it to 
            # become true!

            memo[(i, robbed_0)] = max(
                dfs(i + 2, robbed_0 or (i == 0)) + nums[i],
                dfs(i + 1, robbed_0)
            )
            return memo[(i, robbed_0)]

        # We return dfs(0, False) and not the classic true one
        # because if we set robbed_0 to be true, this tells us 0
        # is already robbed! 
        return dfs(0, False)
        
            