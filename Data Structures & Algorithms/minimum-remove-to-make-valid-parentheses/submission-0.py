class Solution:
    def minRemoveToMakeValid(self, s: str) -> str:
        
        openB = 0
        indexclose = []
        indexopen = []
        for i in range(len(s)):
            if s[i]==')':
                indexclose.append(i)
                if openB>0:
                    indexclose.pop()
                    indexopen.pop()
                    openB-=1
                else:
                    pass
                    #print(s[i], openB, closeB, i)
            elif s[i]=='(':
                indexopen.append(i)
                openB+=1
        res = ''
        for i in range(len(s)):
            if i in indexopen or i in indexclose:
                continue
            res+=s[i]
       
        return res
