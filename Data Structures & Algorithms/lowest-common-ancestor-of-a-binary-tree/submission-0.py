# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        
        def dfs(node, target1, target2): # TODO: may need second argument, need to determine output 
            if node is None:
                return node

            if node == target1 or node == target2:
                return node

            node1 = dfs(node.left, target1, target2)
            node2 = dfs(node.right, target1, target2)

            if node1 is not None and node2 is not None:
                return node
            elif node1 is not None:
                return node1
            
            elif node2 is not None:
                return node2


         
        return dfs(root, p, q)
            
            




"""
[5 *3* 2]
[5 *3* 1] return 3


[5 *3*]
[5 *3* 1 12]
"""        
        