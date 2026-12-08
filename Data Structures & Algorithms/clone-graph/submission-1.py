"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return None

        old_to_new = {}  # maps original node.val -> cloned Node

        def clone(original: 'Node') -> 'Node':
            copy = Node(original.val)
            old_to_new[original.val] = copy

            for neighbor in original.neighbors:
                if neighbor.val not in old_to_new: # have we cloned it before?
                    copy.neighbors.append(clone(neighbor))
                else: # just fill in neighbour
                    copy.neighbors.append(old_to_new[neighbor.val])

            return copy

        return clone(node)
