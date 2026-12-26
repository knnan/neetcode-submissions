class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:

        def dist(x,y):
            return math.sqrt( ((x-0) **2) + ((y-0)**2))
        
        hp = []

        hp = [[dist(x,y),x,y] for x,y in points]

        heapq.heapify(hp)

        res = []

        for _ in range(k):
            dist,x,y = heapq.heappop(hp)
            res.append([x,y])
        return res


        


        
        

        