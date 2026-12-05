# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        prev = None
        current = head
        # I think what's important here is to note that setting sth to be
        # current.next is re-assigning the whole node.
        # Changing current.next only changes current's next pointer!
        while current: # iterate until current becomes null
            temp = current.next
            current.next = prev # reverses the pointer
            prev = current # moves prev forward to prepare for next step
            current = temp # moves current forward
        return prev # as current will be null, prev is the last valid node