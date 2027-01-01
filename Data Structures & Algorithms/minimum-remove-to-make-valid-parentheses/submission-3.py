class Solution:
    def minRemoveToMakeValid(self, s: str) -> str:
        st = []
        openB=0
        closeB=0

        for i in s:
            
            if i=='(':
                openB+=1
            elif i == ')':
                closeB+=1
            if openB < closeB:
                closeB-=1
                continue
            
            st.append(i)
        j = len(st)-1
        while openB != closeB: 
            while j>=0 and st[j]!='(':
                j-=1
            st.pop(j)
            j-=1
            openB-=1
        #print(st, openB,closeB )
        return ''.join(st)