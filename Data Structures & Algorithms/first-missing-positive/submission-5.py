class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:

        nums = set(nums)

        min_val = 0
        max_val = max(nums)
        if max_val<0:
            return 1

        for i in range(min_val, max_val):
            if i+1 not in nums:
                return i+1
        return max_val+1
