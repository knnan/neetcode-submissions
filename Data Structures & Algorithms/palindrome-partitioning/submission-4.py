class Solution:
    def partition(self, s: str) -> List[List[str]]:
        res = []
        path = []

        def isPalindrome(s):
            l = 0
            r = len(s)-1
            while l < r:
                if s[l] != s[r]:
                    return False
                l += 1
                r -= 1
            return True
                    

        def backtrack(i,cur):

            if i == len(s):
                res.append(path.copy())
                return

            piece = cur + s[i]

            if isPalindrome(piece):
                path.append(piece)
                backtrack(i+1,"")
                path.pop()
                
            
            if i + 1 < len(s):
            
                
                backtrack(i+1,piece)
        backtrack(0,"")
        return res
            

            
            
        