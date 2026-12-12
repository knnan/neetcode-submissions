# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:

        """
        1 2 3 4
        n = 2



        """
        dummy = ListNode()
        dummy.next  = head
        prev = dummy
        left = right = head

        i = 0

        while i < n:
            right = right.next
            i += 1
        
        while right:
            prev = left
            right = right.next
            left = left.next
        prev.next = left.next
        return dummy.next
        
        

        