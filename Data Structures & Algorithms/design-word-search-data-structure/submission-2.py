
class Node:
    __slots__ = ("next","is_word")

    def __init__(self):
        self.next = {}
        self.is_word = False

class WordDictionary:

    def __init__(self):
        self.root = Node()
        

    def addWord(self, word: str) -> None:
        cur = self.root

        for ch in word:
            if ch not in cur.next:
                cur.next[ch] = Node()
            cur = cur.next[ch]
        cur.is_word = True
        
    
    def search(self, word: str) -> bool:
        cur = self.root


        def dfs(i,root):
            cur = root

            for k in range(i,len(word)):
                ch = word[k]

                if ch == ".":
                    for child in cur.next.values():
                        if dfs(k+1,child):
                            return True
                    return False
                else:
                    if ch not in cur.next:
                        return False
                    cur = cur.next[ch]
            return cur.is_word
        return dfs(0,self.root)
                

        
