"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        """
        This is very similar to the clone graph question
        """

        old_to_copy = {}

        def clone(old: 'Optional[Node]') -> 'Optional[node]':
            if old is None:
                return None
            copy = Node(old.val)
            old_to_copy[old] = copy

            if old.next not in old_to_copy:
                copy.next = clone(old.next)
            else:
                copy.next = old_to_copy[old.next]

            if not old.random:
                copy.random = None
            
            if old.random not in old_to_copy:
                copy.random = clone(old.random)
            else:
                copy.random = old_to_copy[old.random]

            return copy
        copied = clone(head)
        # print(old_to_copy)
        return copied

        