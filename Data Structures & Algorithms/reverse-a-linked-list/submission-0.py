# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]: 
        prev = None # initiates both the value and its pointer to none
        current = head
        # Reverse list
        while current:
            temp = current.next
            current.next = prev
            prev = current
            current = temp
        
        # Iterate through new list

        
        return prev
        