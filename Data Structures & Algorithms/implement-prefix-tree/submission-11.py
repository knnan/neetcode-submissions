class Node:
    __slots__ = ("next","is_word")

    def __init__(self):
        self.next = {}
        self.is_word = False



class PrefixTree:




    def __init__(self):
        self.root = Node()

        

    def insert(self, word: str) -> None:
        cur = self.root

        for ch in word:
            if ch not in cur.next:
                cur.next[ch] = Node()
            cur = cur.next[ch]
        cur.is_word = True
        return

    def _find(self,word: str) -> bool:
        cur = self.root

        for ch in word:
            if ch not in cur.next:
                return None
            cur = cur.next[ch]
        return cur



    def search(self, word: str) -> bool:
        res = self._find(word)
        if res and res.is_word == True:
            return True
        return False
        

    def startsWith(self, prefix: str) -> bool:
        res = self._find(prefix)

        if res is None:
            return False
        return True
        
        