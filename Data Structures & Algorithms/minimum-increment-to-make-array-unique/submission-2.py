class Solution:
    def minIncrementForUnique(self, nums: List[int]) -> int:
        f = [0]*(max(nums)+len(nums))
        for i in nums:
            f[i] += 1
       
        moves = 0
        for i in range(len(f)):
            if f[i]<=1:
                continue
            
            d = f[i]-1
            f[i+1] += d
            moves += d
        return moves
            