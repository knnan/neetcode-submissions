"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':

        if head is None:
            return
        d = Node(0)
        nodes = {}

        cur = head

        while cur:
            nodes[cur] = Node(cur.val,cur.next,cur.random)
            cur = cur.next
        
        cur_old = head
        cur = d
        cur.next = nodes[head]
        cur = cur.next

        while cur:
            if cur.next is not None:
                cur.next = nodes[cur.next]
            if cur.random is not None:
                cur.random = nodes[cur.random]
            cur = cur.next
        return d.next
            




        