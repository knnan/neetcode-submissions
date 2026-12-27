class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        time =  0

        q = deque()

        freq = Counter(tasks)

        hp = [-v for k,v in freq.items()]
        heapq.heapify(hp)

    
        while hp or q:
            time += 1

            if not hp:
                time = q[0][1]
            else:
                cnt = 1 + heapq.heappop(hp)
                if cnt:
                    q.append([cnt, time + n])
            if q and q[0][1] == time:
                heapq.heappush(hp,q.popleft()[0])
        return time




        