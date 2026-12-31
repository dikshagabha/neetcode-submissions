class Solution:
    def findMin(self, nums: List[int]) -> int:
        # if len(nums)<=2:
        #     return min(nums)

        def bs(i, j):
            if abs(i-j)<2:
                return min(nums[i], nums[j])
            mid = i+((j-i)//2)
            #print(mid)
            if nums[i]>nums[mid]:
                return bs(i, mid)
            if nums[j]<nums[mid]:
                return bs(mid, j)
            return nums[i]
        
        return bs(0, len(nums)-1)