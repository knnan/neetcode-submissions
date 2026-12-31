class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:

        res = []
        cur = []
        count = Counter(candidates)
        A = list(count.keys())


        def backtrack(i,total):
            if total == target:
                res.append(cur.copy())
                return
            
            if total > target or i >= len(A):
                return

            # choice 1 - take 1 copy
            if count[A[i]] > 0: 
                cur.append(A[i])
                count[A[i]] -= 1
                backtrack(i,total + A[i])
                cur.pop()
                count[A[i]] += 1

            # choce 2 - ignore this elemt

            backtrack(i+1,total)
        
        backtrack(0,0)
        return res



        