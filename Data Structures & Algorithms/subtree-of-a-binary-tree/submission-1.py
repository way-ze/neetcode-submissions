# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        # idea: find the subroot's root first
        # Then dfs through the main root checking if each values matching
        # If there's one mismatch or we reach children we return false otherwise true

        # Runtime:
        # - O(n) time as we visit once per node
        # - O(n) space thanks to recursion stack

        def dfs(tree1, tree2) -> bool:
            # we note that we have to get to the bottom of both trees for this to work
            # think about flowing up using booleans and "and"!
            if tree1 is None and tree2 is None:
                # both reached the end
                return True
            
            if tree1 is None or tree2 is None: # use ors instead of is not none / is none...
                return False
            
            if tree1.val != tree2.val: # values don't match
                return False

            else:
                return dfs(tree1.left, tree2.left) and dfs(tree1.right, tree2.right)

        
        # This case will never trigger since subroot will never be empty
        if root is None and subRoot is None:
            return True
        
        if root is None and subRoot is not None:
            # we've reached the end of the main tree but the subroot isn't done yet
            return False

        if root is not None and subRoot is None:
            return True # empty subroot is always a subtree!
        

        return (
            dfs(root, subRoot)
            or self.isSubtree(root.left, subRoot)
            or self.isSubtree(root.right, subRoot)
        )
        