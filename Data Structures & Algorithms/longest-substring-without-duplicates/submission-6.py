class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l = 0
        res = 0
        counts = defaultdict(int)
        for r in range(len(s)):
            counts[s[r]]+=1
            if counts[s[r]]>1:
                while l<r and counts[s[r]]>1:
                    counts[s[l]]-=1
                    if counts[s[l]]==0:
                        del counts[s[l]]
                    l+=1
            res=max(res, r-l+1)
        return res
