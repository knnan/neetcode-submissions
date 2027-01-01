class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        res = []
        path = []
        hm = {
            "2" :"abc",
            "3" : "def",
            "4" : "ghi",
            "5" : "jkl",
            "6" : "mno",
            "7" : "pqrs",
            "8" : "tuv",
            "9" : "wxyz",
        }
        
        if not digits:
            return res

        def bt(i):
            if i >= len(digits):
                res.append("".join(path))
                return
            no = digits[i]
            for c in hm[no]:
                path.append(c)
                bt(i+1)
                path.pop()
        bt(0)
        return res
