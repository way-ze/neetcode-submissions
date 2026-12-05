# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        """
        Idea: take advantage of the BST property
        By default, the root is the ancestor of all nodes
        Then we basically navigate to where the node is
        between p and q and try to get it as far down as possible
        """
        # so we don't have to deal with BS
        min_val = min(p.val, q.val)
        max_val = max(p.val, q.val)
        def dfs(node: TreeNode):
            # should check if node is anscestor?
            # maybe output bool
            if not node.left and not node.right:
                # What's the base case?
                return node
            else:
                # 3 cases:
                # min_val, max_val < an -> go down left
                # min_val < an < max_val -> we're good
                # min_val, max_val > an -> go down right
                if min_val < node.val and max_val < node.val:
                    return dfs(node.left) # current an too big
                elif min_val > node.val and max_val > node.val:
                    return dfs(node.right) # current an too small
                else:
                    return node

        return dfs(root)
