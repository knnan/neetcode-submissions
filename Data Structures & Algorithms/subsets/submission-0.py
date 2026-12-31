class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:

        res = []
        def com(l,ans):
            nonlocal res
            if not l:
                return

            for i in range(len(l)):
                cur = ans [:]
                cur.append(l[i])

            
                res.append(cur)
                com(l[i+1:],cur[:])
        res.append([])
        com(nums,[])
        return res
            



        