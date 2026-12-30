class Solution:
    def lengthOfLongestSubstringTwoDistinct(self, s: str) -> int:
        if len(s)<=2:
            return len(s)
        l = 0
        res = 2
        c = {}
        for r in range(0, len(s)):
            #print(l, r, c, s[l:r])
            if s[r] not in c.keys() and len(c)==2:
                while l<r and len(c)==2:
                    c[s[l]]-=1
                    if c[s[l]]==0:
                        del c[s[l]]
                    l+=1
            c[s[r]] = c.get(s[r], 0)+1
            #print(l, r, c, s[l:r])
            res = max(res, r-l+1)
        return res