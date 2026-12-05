# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

# Use fast and slow ansatz.

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        """
        Fast and slow pointer
        """
        dummy = ListNode()
        dummy.next = head

        fast = dummy
        slow = dummy

        while fast.next and fast.next.next:
            fast = fast.next.next
            slow = slow.next
            if fast == slow:
                return True
        return False

        