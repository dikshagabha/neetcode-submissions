class Solution:
    def isMajorityElement(self, nums: List[int], target: int) -> bool:
        c  = 0
        for i in nums:
            if i==target:
                c+=1
        n = len(nums)/2
        return True if c>n else False
