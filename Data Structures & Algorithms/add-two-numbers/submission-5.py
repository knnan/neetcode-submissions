# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:

        a = l1
        b = l2
        d = ListNode()
        cur = d
        carry = 0
        Node = ListNode
        def getVal(val):
            if val <= 9:
                return (val,0)
            else:
                return ( val % 10, val // 10)

        while a and b:
            val,carry = getVal(a.val+b.val+carry)
            n = Node(val)
            n.next = cur.next
            cur.next = n
            cur = cur.next
            a = a.next
            b = b.next
        
        while a:

            val,carry = getVal(a.val + carry)
            n = Node(val)
            n.next = cur.next
            cur.next = n

            cur = cur.next
            a = a.next
        while b:
            val,carry = getVal(b.val+carry)
            n = Node(val)
            n.next = cur.next
            cur.next = n
            cur = cur.next
            b = b.next
        
        if carry > 0:
            n = Node(carry)
            n.next = cur.next
            cur.next = n
            
        return d.next
        