class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        """
        Idea: you go through a decision tree, making a choice
        whether to include or exclude a node.

        We use dfs
        """
        res = []
        subset = [] # we will be modifying this

        def dfs(i: int): # i is the index!
            if i >= len(nums): # base case when we're at the end
                return res.append(subset.copy()) # copy is important!
            
            

            # include
            subset.append(nums[i])
            dfs(i + 1)

            # exclude
            subset.pop()
            dfs(i + 1) # runs on a different subset!
            return
        dfs(0)
        return res
        