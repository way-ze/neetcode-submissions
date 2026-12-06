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
        # initialise table, inf so that min always works
        min_coins = {i: float('inf') for i in range(amount+1)}
        
        # 0 amounts needs 0 coins
        min_coins[0] = 0
        
        # skip the smallest coin
        for i in range(min(coins), amount+1):
            for coin in coins:
                if i - coin >= 0: # valid lookup was found
                    min_coins[i] = min(
                        min_coins[i],           # current best val inside
                        min_coins[i-coin] + 1   # previous "back" value
                    )
        
        # if no possible compatible amount was found:
        if min_coins[amount] == float('inf'):
            return -1
        return min_coins[amount]

        """
        Runtime Analysis:
        Space: O(amount) as we need a hash map of size amount
        Time: O(len(coins) * amount) as due to the two for loops
        """
