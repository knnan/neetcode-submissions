# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:

        d = ListNode()
        d.next = head

        group_prev = d

        while True:

            kth = self.getKth(group_prev,k)
            if not kth:
                break

            end = kth

            group_next = kth.next

            prev = group_next
            cur = group_prev.next

            while cur is not group_next:
                nxt = cur.next
                cur.next = prev
                prev = cur
                cur = nxt

            nxt = group_prev.next
            group_prev.next = end
            group_prev = nxt
        return d.next
            
            

    def getKth(self,node,k):
        while node and k > 0:
            node = node.next
            k -= 1
        return node

            
            
            








        