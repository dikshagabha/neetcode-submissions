class Solution:
    def minDeletions(self, s: str) -> int:
        m = {}
        for i in s:
            m[i] = m.get(i, 0)+1
        
        #m = list(m.values())
        res=0
        used = set()
        for k, c in m.items():
            while c in used and c>0:
                res+=1
                c-=1
            used.add(c)
        return res