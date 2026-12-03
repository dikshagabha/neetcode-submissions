class Solution:
    def minDeletions(self, s: str) -> int:
        m = {}
        for i in s:
            m[i] = m.get(i, 0)+1
        
        m = sorted(m.values())
        res=0
        used = set()
        used.add(m[0])
        for i in range(1, len(m)):
            while m[i] in used and m[i]>0:
                res+=1
                m[i]-=1
            used.add(m[i])
        print(m)
        return res