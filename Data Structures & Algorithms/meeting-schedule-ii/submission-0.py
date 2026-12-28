"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, meetings: List[Interval]) -> int:
        m = defaultdict(int)
        for k in meetings:
            m[k.start] += 1
            m[k.end] -=1 
        k = 0
        total_rooms=0
        allocatedrooms = {}
        used_rooms=set()
        
        for i in sorted(m):
            k+=m[i]
            total_rooms = max(k, total_rooms)
            allocatedrooms[i] = k-1
        res = []
        # for start, end in meetings:
        #     res.append(allocatedrooms[start])
        return total_rooms