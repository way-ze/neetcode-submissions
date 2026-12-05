# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    # Be careful. This is not the same as the maximum depth
    # But if we look at any node, we can take the maximum depth of the left
    # and add it to the max depth of the right.
    
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        if not root: # we go PAST the leaf into null!
            return 0
        else:
            depth = max(self.maxDepth(root.left), self.maxDepth(root.right)) + 1
            return depth
    
    
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        if not root:
            return 0
        else:
            # give the children a chance
            diameter = max(
                self.maxDepth(root.left) + self.maxDepth(root.right),
                self.diameterOfBinaryTree(root.left),
                self.diameterOfBinaryTree(root.right)
            )
            return diameter