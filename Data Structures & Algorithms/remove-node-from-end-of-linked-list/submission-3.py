# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next



class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        """
        Naive solution is to convert this to an array, remove the len(list) - nth
        element and then convert back to LL. This however would take O(n) time and O(n)
        space which is not optimal.


        LL involves reversing the whole list, going back n spaces, removing that element,
        then rereversing the list back.
        """

        # # hard code if there's only one node i.e. head.next == None
        # if not head.next:
        #     head = None
        #     return head

        # reverse the normal list
        prev = None
        current = head

        while current:
            temp = current.next
            current.next = prev
            prev = current
            current = temp
        
        # prev is the head of the reversed list!
        if n == 1: # just get rid of the last element
            temp = prev.next # mark 2nd to last guy
            prev.next = None # isolate last node
            prev = temp # move prev
        else: 
            # move "back" n times
            back1 = prev
            back2 = prev   
            for _ in range(n-1):
                print("poop")
                # keep track of the back1 and its previous
                back2 = back1
                back1 = back1.next
            # point back2 to back1.next
            # remove back1's pointer to null
            back2.next = back1.next
            back1.next = None

        # rereverse everything again
        current = prev # prev is the new head
        prev = None
        while current:
            temp = current.next
            current.next = prev
            prev = current
            current = temp
        # return prev...again
        return prev
        