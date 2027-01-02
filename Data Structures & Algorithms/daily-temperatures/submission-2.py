class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        res = [0]*len(temperatures)
        s = []
        for r in range(len(temperatures)):
            # if len(s)==0:
            #     s.append((temperatures[r],r))
            #     continue
            
            while s and s[-1][0]<temperatures[r]:
                cur, indes=s.pop()
                res[indes] = r-indes
            s.append((temperatures[r],r))
        return res