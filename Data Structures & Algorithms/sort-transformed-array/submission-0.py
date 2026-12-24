class Solution:
    def sortTransformedArray(self, nums: List[int], a: int, b: int, c: int) -> List[int]:
        res = [0]*len(nums)

        for i in range(len(nums)):
            curnum = nums[i]
            r = a*curnum*curnum + b*curnum + c
            res[i] = r
            j=i
            while j>0 and res[j]<=res[j-1]:
                res[j], res[j-1] = res[j-1], res[j]
                j-=1 
        return res