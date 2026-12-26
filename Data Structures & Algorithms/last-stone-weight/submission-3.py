class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        hp = [-1* x for x in stones]
        heapq.heapify(hp)

        while len(hp) > 1:
            a = heapq.heappop(hp) * -1
            b = heapq.heappop(hp) * -1

            if a == b:
                continue
            elif a < b:
                val = (b-a) * -1
                heapq.heappush(hp,val)
            else:
                val = (a -b ) * -1
                heapq.heappush(hp, val)
        return hp[0]*-1 if hp else 0

        