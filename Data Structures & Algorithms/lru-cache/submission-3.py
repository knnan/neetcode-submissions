class Node:
    def __init__(self,key=0,val=0):
        self.key = key
        self.val = val
        self.prev = self.next = None
class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.size = 0
        self.hm = {}
        self.right = Node()
        self.left = Node()

        self.left.next = self.right
        self.right.prev = self.left
    
    def remove(self,node):
        prev = node.prev
        nxt = node.next
        prev.next = nxt
        nxt.prev = prev
    
    
    def insert(self,node):
        prev = self.right.prev
        nxt = self.right

        node.next = nxt
        node.prev = prev

        prev.next = node
        nxt.prev = node



    
    
        

    def get(self, key: int) -> int:
        if key in self.hm:
            node = self.hm[key]
            self.remove(node)
            self.insert(node)
            return node.val
        return - 1
        

    def put(self, key: int, value: int) -> None:

        if key in self.hm:
            self.hm[key].val = value
            self.get(key)
            return
        node = Node(key,value)

        if self.size == self.capacity: 
            lru = self.left.next
            self.remove(lru)
            del self.hm[lru.key]
            self.size -= 1
        self.insert(node)
        self.hm[key] = node
        self.size += 1
        

        
        


        
