class Solution:
    def largestUniqueNumber(self, nums: List[int]) -> int:
        t = {}

        for i in nums:
            t[i] = t.get(i,0)+1
        
        for i in sorted(t, reverse=True):
            if t[i]==1:
                return i
        return -1