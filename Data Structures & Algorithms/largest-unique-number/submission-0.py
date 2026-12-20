class Solution:
    def largestUniqueNumber(self, nums: List[int]) -> int:
        t = [0]*(max(nums)+1)

        for i in nums:
            t[i]+=1
        
        j = len(t)-1
        while j>0:
            if t[j]==1:
                return j
            j-=1
        
        return -1