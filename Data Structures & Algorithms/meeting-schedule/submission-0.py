"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, meetings: List[Interval]) -> bool:
        m = defaultdict(int)
        
        for meet in meetings:
            m[meet.start] += 1
            m[meet.end] -=1 
        k = 0
        total_rooms=0
        allocatedrooms = {}
        used_rooms=set()
        
        for i in sorted(m):
            k+=m[i]
            if k>1:
                return False
        return True
        #     total_rooms = max(k, total_rooms)

        #     allocatedrooms[i] = k-1
        # res = []
        # for start, end in meetings:
        #     res.append(allocatedrooms[start])
        # return (total_rooms, res)