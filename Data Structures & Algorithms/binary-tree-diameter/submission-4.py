# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    
    def __init__(self, bestdiameter=0):
        self.bestdiameter = bestdiameter

    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        self.bestdiameter = 0

        def dfs(node):
            # reach leaf node
            if not node:
                return 0
            # go from left and keep searching
            left_height = dfs(node.left)
            # go from right and keep searching
            right_height = dfs(node.right)

            # update
            self.bestdiameter = max(self.bestdiameter, left_height + right_height)
            combined_height = 1 + max(left_height, right_height) 
            return combined_height

        dfs(root)
        return self.bestdiameter