# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        """
        My Ansatz is to send a fast pointer to the end at 2x the speed of a
        slow pointer. Then the fast pointer will reach the end, and the slow
        pointer will reach the middle.

        Then reverse the LL between slow and fast (i.e. the latter half),
        Then start from the head and the tail and join each bit together
        """

        # we do not need dummy!!!!

        # setup
        # dummy = ListNode()
        # dummy.next = head # keep the original head saved
        fast = slow = head

        # fast slow run through
        while fast.next and fast.next.next: # make first half longer than second for odd
            fast = fast.next.next
            slow = slow.next
        # now fast is at the end and slow is in the middle.
        

        # reverse LL between slow and fast:
        prev = None # NOT LISTNODE. FOLLOW REVERSE EXACTLY
        current = slow.next
        
        # cut slow off from the LL
        slow.next = None
        while current:
            temp = current.next
            current.next = prev
            prev = current
            current = temp
        
        # join the prev and dummy lists together
        while prev and head:
            temph = head.next
            tempp = prev.next
            head.next = prev
            prev.next = temph
            head = temph
            prev = tempp

        return

