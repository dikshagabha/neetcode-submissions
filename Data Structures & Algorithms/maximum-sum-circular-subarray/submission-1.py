class Solution:
    def maxSubarraySumCircular(self, nums: List[int]) -> int:
        n = len(nums)
        dp = [-float('inf')]*n
       
        for i in range(n):
            visited= set()
            visited.add(i)
            j = (i+1)%n
            s = nums[i]
            dp[i] = max(dp[i], s)
            while j not in visited:
                visited.add(j)
                s+=nums[j]
                dp[i] = max(dp[i], s)
                j = (j+1)%n
        
        return max(dp)