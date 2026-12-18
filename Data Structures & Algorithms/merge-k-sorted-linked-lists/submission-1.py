# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        return self.sort(lists,0,len(lists)- 1)


    
    
    def sort(self,lists,l,r):
        if l > r:
            return None
        if l == r:
            return lists[l]

        m = l + (r-l)//2

        a = self.sort(lists,l,m)
        b = self.sort(lists,m+1,r)

        return self.merge(a,b)

    def merge(self,a,b):

        d = ListNode(0)
        cur = d

        while a and b:
            if a.val <= b.val:
                cur.next = a
                a = a.next
            else:
                cur.next = b
                b = b.next
            cur = cur.next
        
        if a:
            cur.next = a
        if b:
            cur.next = b
        return d.next




        

      

       

            

        