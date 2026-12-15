class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums)==0:
            return 0

        # m = defaultdict(int)
        # for i in nums:
        #     m[i] = m[i-1]+1+m[i+1]
        #     m[i+1] = 

        nums=set(nums)
        res = 1
        for i in nums:
            if i-1 not in nums:
                j = i
                while j in nums:
                    j+=1
            
                res = max(res, j-i)
           
        return res
        
        # max_val = max(nums)
        # s = [0]*(max_val+1)

        # for i in nums:
        #     s[i]=1
        # i=0
        # res = 0
        # while i<len(s):
        #     if s[i]==0:
        #         i+=1
        #         continue
                
        #     j=i+1
        #     while j<len(s) and s[i]==s[j]:
        #         j+=1
        #     res = max(res, j-i)
        #     i+=j
        # return res
            
