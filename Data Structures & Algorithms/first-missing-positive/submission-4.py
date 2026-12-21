class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        min_val = 0
        max_val = max(nums)
        if max_val<0:
            return 1

        
        # if min_val<0:
        #     min_val=0
        
        for i in range(min_val, max_val):
            if i+1 not in nums:
                res=i+1
                return res
        return max_val+1

        # res = float('inf')
        # for i in nums:
        #     if i+1>0 and i+1 not in nums:
        #         res = min(res, i+1)
        

        return res