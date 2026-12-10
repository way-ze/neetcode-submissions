class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        """
        Bottom up dp
        """
        L = 0
        max_P = 0

        for R in range(1, len(prices)):
            print(f"L = {L}, prices[L] = {prices[L]}, R = {R}, prices[R] = {prices[R]}, profit = {prices[R] - prices[L]}")
            if prices[L] < prices[R]:
                # found a profitable day, so this L is a good candidate
                # save our best try
                max_P = max(max_P, prices[R] - prices[L])
            else:
                # This is a bad L. Move L forward.
                L = R
        return max_P