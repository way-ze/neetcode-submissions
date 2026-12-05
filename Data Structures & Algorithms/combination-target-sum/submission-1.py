class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        """
        Idea:
        1) sort the numbers into decreasing order (O(nlogn))
        2) start with biggest elements and then do we insert the 2nd biggest one?
        if yes then do we insert the 2nd biggest one? if yes etc.
        If we overshoot the target then we need to go back up one level
        """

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
        
