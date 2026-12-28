class Solution:
    def canConstruct(self, s: str, k: int) -> bool:
        if len(s)<k:
            return False
        maps = {}
        for i in s:
            maps[i] = maps.get(i, 0)+1

        charspalind = 0
        extras = 0
        for c, val in maps.items():
            charspalind+=val//2
            maps[c] = val%2
            extras+=maps[c]
        
        return extras<=k