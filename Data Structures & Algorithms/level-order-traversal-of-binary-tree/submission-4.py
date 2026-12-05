# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

# BFS version
from collections import deque

"""
Idea: every time you reach a child, you need to put the node(s) into the queue
Don't pop until you put its children into the queue
Queue is FIFO and you pop from the left
Make sure the queue is empty before ending the while loop
BFS is not recursive
I remember we need the length of q but I don't remember why
"""

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        # initialise
        Q = deque()
        result = []
        if not root:
            return result
        Q.append(root) # Q has to store treenodes
        while Q:
            lenq = len(Q)
            # Get current node, pop from queue
            level = []
            for _ in range(lenq):
                current = Q.popleft()
                # print(current.val)
                if current.left:
                    Q.append(current.left)
                if current.right:
                    Q.append(current.right)
                if current:
                    level.append(current.val)
                # print(level)
            result.append(level)
        return result
