# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

from typing import Tuple, List, Optional

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        def dfs(node: Optional[TreeNode], min, max) -> bool:
            if node is None:
                return True # may need to pass sth else
            else:
                parents = min < node.val and max > node.val
                if not parents:
                    return False
                
                leftvalid = dfs(node.left, min, node.val)
                rightvalid = dfs(node.right, node.val, max)
                return leftvalid and rightvalid
                # leftvalid = node.left.val < node.val

                # leftnodes = [node1.val, node2.val] < node.val
                # rightnodes = [node3.val, node4.val ] > node.va
                # dfs(node.left, leftnodes)



        return dfs(root, float('-inf'), float('inf'))
    



