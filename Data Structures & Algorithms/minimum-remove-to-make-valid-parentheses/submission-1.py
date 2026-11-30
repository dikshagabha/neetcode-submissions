class Solution:
    def minRemoveToMakeValid(self, s: str) -> str:
        #one stack answer
        s = list(s)
        st = []
        for i in range(len(s)):
            if s[i]=='(':
                st.append(i)
            elif s[i]==')':
                if len(st):
                    st.pop()
                else:
                    s[i] = ""
        while st:
            i = st.pop()
            s[i] = ""
        return "".join(s)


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
            elif s[i]=='(':
                indexopen.append(i)
                openB+=1
        res = ''
        for i in range(len(s)):
            if i in indexopen or i in indexclose:
                continue
            res+=s[i]
       
        return res
