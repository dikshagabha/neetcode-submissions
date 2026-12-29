class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        def twosum(l, r, target):
            res = []
            while l<r:
                cs = nums[l]+nums[r]
                if cs==target:
                    res.append([nums[l], nums[r], -target])
                    l+=1
                    r-=1
                    while l<r and nums[l]==nums[l-1]:
                        l+=1
                    while l<r and nums[r]==nums[r+1]:
                        r-=1
                elif cs>target:
                    r-=1
                else:
                    l+=1
            return res
        
        nums.sort()
        res = []
        
        for first in range(len(nums)):
            if nums[first] > 0: 
                continue
            if first>0 and nums[first-1]==nums[first]:
                continue
            
            curval = nums[first]
            l, r= first+1, len(nums)-1
            exitst = twosum(l, r, -curval)
            if len(exitst):
                res.extend(exitst)
           
            
        return res
