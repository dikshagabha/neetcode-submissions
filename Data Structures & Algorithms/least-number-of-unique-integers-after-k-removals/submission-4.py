class Solution:
    def findLeastNumOfUniqueInts(self, arr: List[int], k: int) -> int:
        m = {}
        for i in arr:
            m[i] = m.get(i, 0)+1
        
        m = sorted(m.values())
       
        for i, count in enumerate(m):
            if k >= count:
                k -= count
            else:
                return len(m) - i
        return 0
