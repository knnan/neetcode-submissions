class Node:
    def __init__(self,data=0,end=False):
        self.data =data
        self.next = [None] * 26
        self.end = end


class PrefixTree:



    def __init__(self):
        self.root = Node()

    def i(self,ch):
        return ord(ch) - ord('a')
        

    def insert(self, word: str) -> None:

        cur = self.root

        i = 0

        while i < len(word) and cur.next[self.i(word[i])]:
                ch = self.i(word[i])
                cur = cur.next[ch]
                i += 1

        if i == len(word):
            cur.end = True
            return

        while i < len(word): 
            ch = self.i(word[i])

            cur.next[ch] = Node(word[i])
            cur = cur.next[ch]
            i += 1
        cur.end = True


    def search(self, word: str) -> bool:

        i = 0
        cur = self.root
        for ch in word:

            if cur.next[self.i(ch)] is None:
                return False
            cur = cur.next[self.i(ch)]
        if cur.end == True:
            return True
        else:
            return False
        

    def startsWith(self, prefix: str) -> bool:

        cur = self.root

        for ch in prefix:
            if not cur.next[self.i(ch)]:
                return False
            cur = cur.next[self.i(ch)]
        return True

        
        