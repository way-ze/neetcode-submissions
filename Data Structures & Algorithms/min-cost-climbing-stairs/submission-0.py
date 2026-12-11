class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        # idea: top down DP
        memo = {}
        n = len(cost)
        def dfs(i):
            if i >= n:
                return 0
            if i == n-1:
                return cost[n-1]

            if i in memo:
                return memo[i]

            memo[i] = min(dfs(i+1), dfs(i+2)) + cost[i]
            return memo[i]
        # we can start at index 0 or index 1!!!
        return min(dfs(0), dfs(1))   