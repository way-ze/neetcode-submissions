class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        """
        Naive way: we use backtracking.
        We start at the end of the array.
        This reminds me strongly of "combination sum" except
        we only need to output the minimum number of coins and not every combination.
        Then we take the combination sum with the least elements.
        This is O(n*2^n) time and space so we wanna reduce this

        So I'm assuming the DP part comes from us being able to reuse stuff we did
        in combination sum. Especially the minimum number of coins part can be
        reused. Can we assume coins is sorted?

        We should make a hash table
        """
        min_coins = {i: float('inf') for i in range(amount+1)}
        min_coins[0] = 0
        for i in range(min(coins), amount+1):
            for coin in coins:
                if i - coin >= 0:
                    min_coins[i] = min(min_coins[i], min_coins[i-coin] + 1)
        print(min_coins)
        if min_coins[amount] == float('inf'):
            return -1
        return min_coins[amount]



"""
Reminder: Combination Sum
class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []
        
        comb = [] # combinations go here
        curr = 0
        def dfs(i: int, curr: int):
            if curr == target: # good! append
                res.append(comb.copy())
                return 

            if curr > target or i >= len(nums): # we overshot :(
                return # don't do anything!!!!

            comb.append(nums[i])
            dfs(i, curr + nums[i])

            comb.pop()
            dfs(i+1, curr)
        dfs(0, 0)
        return res
        

"""