# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

from typing import List

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        nodes_p = []
        nodes_q = []
        def dfs(node: Optional[TreeNode], nodes_list: List[TreeNode]) -> None:
            if node is None:
                nodes_list.append(None)
                return
            else:
                nodes_list.append(node.val)
                dfs(node.left, nodes_list)
                dfs(node.right, nodes_list)
                return
        dfs(p, nodes_p)
        dfs(q, nodes_q)
        return nodes_p == nodes_q
        