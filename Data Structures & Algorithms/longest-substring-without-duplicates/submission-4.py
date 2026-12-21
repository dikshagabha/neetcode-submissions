class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        m = {}
        
        l = 0
        n = len(s)
        res = 0

        for r in range(len(s)):
            char = s[r]
            m[char] = m.get(char, 0)+1
            if char in m and m[char]>1:
                while l<r and m[char]>1:
                    m[s[l]]-=1
                    l+=1
            res = max(res, r-l+1)
        return res