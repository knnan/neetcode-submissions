class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:
        l = max(weights)
        r = sum(weights)

        def isValid(mw):
            day = 1
            cur = 0
            for w in weights:
                if cur + w > mw:
                    day  += 1
                    if day > days:
                        return False
                    cur = 0
                cur += w
            return True

        res = r
        while l <=r:
            m = (l +r)//2

            if isValid(m):
                res = min(res,m)
                r = m - 1
            else:
                l = m + 1
        return res
                




        