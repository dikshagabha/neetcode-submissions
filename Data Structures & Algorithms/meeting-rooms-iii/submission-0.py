class Solution:
    def mostBooked(self, n: int, meetings: List[List[int]]) -> int:
        rooms = defaultdict(int)

        usedrooms = []
        freerooms = [i for i in range(n)]

        heapq.heapify(usedrooms)
        heapq.heapify(freerooms)

        for start, end in sorted(meetings):
            while usedrooms and usedrooms[0][0] <= start:
                pick_earlier_free = heapq.heappop(usedrooms)
                heapq.heappush(freerooms, pick_earlier_free[1])

            if len(freerooms):
                current_free = heapq.heappop(freerooms)
                heapq.heappush(usedrooms,[end, current_free])
                rooms[current_free]+=1
            else:
                pick_earlier_free = heapq.heappop(usedrooms)
                heapq.heappush(usedrooms, [(end-start)+pick_earlier_free[0], pick_earlier_free[1]])
                rooms[pick_earlier_free[1]]+=1
        max_val = max(rooms.values())
        
        res = [i for i, j in rooms.items() if j==max_val]
        return min(res)