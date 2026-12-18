class MyCalendarTwo:
    
    def __init__(self):
        self.times = []
        self.n = 0
        self.curmin = float('inf')
        self.curmax = -float('inf')
        self.m = defaultdict(int)

    def book(self, startTime: int, endTime: int) -> bool:
        self.m[startTime] += 1
        self.m[endTime] -= 1
        k = 0
        for i in sorted(self.m):
            k+=self.m[i]
            if k>=3:
                self.m[startTime] -= 1
                self.m[endTime] += 1
                return False
               
        
        return True



# Your MyCalendarTwo object will be instantiated and called as such:
# obj = MyCalendarTwo()
# param_1 = obj.book(startTime,endTime)