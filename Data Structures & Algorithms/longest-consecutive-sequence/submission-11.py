class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums)==0:
            return 0
        nums =set(nums)
        m = {}
        for i in nums:
            if i not in m:
                m[i]=0
            if i-1 not in m:
                m[i-1]=0
            if i+1 not in m:
                m[i+1] = 0
            l, r = m[i-1], m[i+1]
            total = l+1+r
            m[i], m[i-l], m[i+r] = total, total, total
           
        return max(m.values()) 

        # nums=set(nums)
        # res = 1
        # for i in nums:
        #     if i-1 not in nums:
        #         j = i
        #         while j in nums:
        #             j+=1
            
        #         res = max(res, j-i)
           
        # return res
        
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
            
