class Solution:
    def maxNumberOfBalloons(self, text: str) -> int:
        s = {}
        for i in text:
            if i in 'balon':
                s[i]=s.get(i, 0)+1
        if len(s)<5:
            return 0
        s['l'] //= 2
        s['o'] //= 2
        return min(s.values())