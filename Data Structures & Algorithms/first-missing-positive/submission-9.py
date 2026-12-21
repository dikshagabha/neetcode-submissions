class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        n = len(nums)

        for i in range(n):
            if nums[i]<=0:
                nums[i]=n+1

        for i in range(n):
            c = abs(nums[i])

            if 1 <= c <= n:
                nums[c-1] = -abs(nums[c-1])
        print(nums)
        for i in range(n):
            if nums[i] > 0:
                return i+1
       
        return n+1

        nums = set(nums)

        min_val = 0
        max_val = max(nums)
        if max_val<0:
            return 1

        for i in range(min_val, max_val):
            if i+1 not in nums:
                return i+1
        return max_val+1
