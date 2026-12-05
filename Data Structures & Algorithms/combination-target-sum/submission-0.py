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
        nums_sorted = sorted(nums, reverse=True) # costs O(nlogn)
        curr = 0
        def dfs(i: int, curr: int):
            if curr == target: # good! append
                res.append(comb.copy())
                return 

            if curr > target or i >= len(nums): # we overshot :(
                return # don't do anything!!!!

            comb.append(nums_sorted[i])
            dfs(i, curr + nums_sorted[i])

            comb.pop()
            dfs(i+1, curr)
        dfs(0, 0)
        return res
        
"""
class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        Idea: you go through a decision tree, making a choice
        whether to include or exclude a node.

        We use dfs
        res = []
        subset = [] # we will be modifying this

        def dfs(i: int): # i is the index, or the layer of the tree
            if i >= len(nums): # base case when we're at the end
                # we're at the leaves
                res.append(subset.copy()) # copy is important!
                return 
            
            # include, kinda like dfs(left)
            subset.append(nums[i])
            dfs(i + 1)

            # exclude, kinda like dfs(right)
            subset.pop()
            dfs(i + 1) # runs on a different subset!
            return
        dfs(0)
        return res
"""