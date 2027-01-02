class Node:
    def __init__(self,val=0,next=None):
        self.val = val
        self.next = next

class LinkedList:
    
    def __init__(self):
        self.head = None

    
    def get(self, index: int) -> int:

        cur = self.head
        for _ in range(index):
            if not cur:
                return -1
            cur = cur.next

        return -1 if not cur else cur.val
        
        
        

    def insertHead(self, val: int) -> None:
        if self.head is None:
            self.head = Node(val)
            return 

        node = Node(val)
        node.next = self.head
        self.head = node
        return
        
        

    def insertTail(self, val: int) -> None:

        d = Node()
        d.next = self.head
        cur = d

        while cur.next:
            cur = cur.next
        cur.next = Node(val)
        self.head = d.next
        return
        

    def remove(self, index: int) -> bool:

        d = Node()
        d.next = self.head

        cur = d


        for _ in range(index):
            if not cur.next:
                break
            cur = cur.next
        if cur is None or cur.next is None:
            return False
        
        tmp = cur.next.next
        cur.next = tmp
        self.head = d.next
        return True

        

    def getValues(self) -> List[int]:
        res = []

        cur = self.head
        while cur:
            res.append(cur.val)
            cur = cur.next
        return res
            
        
