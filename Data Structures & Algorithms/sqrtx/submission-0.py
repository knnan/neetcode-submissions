class Solution:
    def mySqrt(self, x: int) -> int:

        l = 0
        r = x
        ans = -1
        while l<=r:
            m = (l+r)//2

            val = m*m

            if val == x:
                return m
            elif val < x:
                ans = m
                l = m + 1
            else:
                r = m - 1
        return ans
        