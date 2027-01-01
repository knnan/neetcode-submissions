class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:

        freq = Counter(nums)
        a = list(freq.keys())
        res = []
        path = []


        def backtrack(i):
            if i >= len(a):
                res.append(path.copy())
                return
            
            if freq[a[i]] > 0 :
                path.append(a[i])
                freq[a[i]] -= 1
                backtrack(i)
                path.pop()
                freq[a[i]] += 1
            backtrack(i+1)
        backtrack(0)
        return res

            
        
        