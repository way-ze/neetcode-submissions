# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:

    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        def dfs(node):
            """
            returns [if tree is balanced, maxheight]
            """
            
            if node is None:
                return True, 0
            else:
                left_bal, left_h = dfs(node.left)
                right_bal, right_h = dfs(node.right)

                maxheight = max(left_h, right_h)
                isbalance = abs(left_h - right_h) <= 1 and left_bal and right_bal
                
                return isbalance, maxheight+1
        balanced, maxheight_whole = dfs(root)
        return balanced
