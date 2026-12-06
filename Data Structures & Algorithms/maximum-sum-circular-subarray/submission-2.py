class Solution:
    def maxSubarraySumCircular(self, nums: List[int]) -> int:
        #kadane's Algorithm

        curmax, curmin = 0, 0
        total = 0
        globalmax, globalmin = nums[0], nums[0]
        for num in nums:
           curmax = max(num, curmax+num)
           globalmax = max(globalmax, curmax)

           curmin = min(num, curmin+num)
           globalmin = min(curmin, globalmin)
           total+=num

        
        return max(globalmax, total-globalmin) if globalmax>0 else globalmax
        
        prefix_sum = [0]*n
        suffix_sum = [0]*n

        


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