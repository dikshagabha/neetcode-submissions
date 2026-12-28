class Solution:
    def canConstruct(self, s: str, k: int) -> bool:
        if len(s)<k:
            return False
        maps = {}
        for i in s:
            maps[i] = maps.get(i, 0)+1

        charspalind = 0
        for c, val in maps.items():
            charspalind+=val//2
            maps[c] = val%2
        
        extras = sum(maps.values())
        return extras<=k
        extrasthatcannotbeused = charspalind-extras
        if extrasthatcannotbeused<0:
            return False
        print(extras,extrasthatcannotbeused)
        if k>=extras+extrasthatcannotbeused:
            return True
        return False