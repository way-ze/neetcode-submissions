# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right


# Idea: depth at current node is max(depth of left branch, depth of right branch) 
# if we are at a leaf, the depth is just 1.

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        if not root: # if leaf
            return 0
        else:
            depth = max(self.maxDepth(root.left), self.maxDepth(root.right)) + 1
            return depth
        