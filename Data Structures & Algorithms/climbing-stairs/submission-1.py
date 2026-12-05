class Solution:
    def climbStairs(self, n: int) -> int:
        # bottom up dp.
        one, two = 1, 1

        for i in range(n-1):
            temp_one = one
            one = one + two
            two = temp_one 

        return one