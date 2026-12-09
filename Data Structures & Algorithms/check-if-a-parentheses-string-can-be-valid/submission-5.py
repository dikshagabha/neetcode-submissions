class Solution:
    def canBeValid(self, s: str, locked: str) -> bool:
        if len(s)%2:
            return False
        lockedS = []
        unlockedS = []
        for i in range(len(s)):
            if locked[i]=='0':
                unlockedS.append(i)
                continue
            if s[i]=='(':
                lockedS.append(i)
                continue
            
            if len(lockedS):
                lockedS.pop()
            elif len(unlockedS):
                unlockedS.pop()
            else:
                return False
        while lockedS and unlockedS:
            if unlockedS[-1] < lockedS[-1]:
                return False
            lockedS.pop()
            unlockedS.pop()
        return len(lockedS)==0 and len(unlockedS)%2==0
            