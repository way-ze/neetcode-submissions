# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode()
        current = dummy # I believe our final LL can be formed here
        l1 = list1
        l2 = list2

        while l1 and l2: # keep going until one of the lists reaches null (EXPLAIN WHY) 
        # seems like cat and mouse game where you move current up and down depending on conditions
        # ordering of this cat and mouse is careful
            if l1.val < l2.val:
                current.next = l1
                current = l1
                l1 = l1.next
            else:
                current.next = l2
                current = l2
                l2 = l2.next
        # clean up remaining bits
        if l2:
            current.next = l2
        if l1:
            current.next = l1

        return dummy.next # this was the very first "current" before while loop