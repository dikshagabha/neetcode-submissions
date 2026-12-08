class Solution:
    def dividePlayers(self, skill: List[int]) -> int:
        s = sorted(skill)
        n = len(s)-1
        minsum = s[0]+s[n]
        
        l = 1
        r = n-1
        res = s[0]*s[n]
        
        while l<r:
            if s[l]+s[r]!=minsum:
                return -1
            res+=s[l]*s[r]
            l+=1
            r-=1
        return res
