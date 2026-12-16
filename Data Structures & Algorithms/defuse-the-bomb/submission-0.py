class Solution:
    def decrypt(self, code: List[int], k: int) -> List[int]:
        res = []
        rev = False
        if k<0:
            code.reverse()
            k=-k
            rev = True

        cursum = sum(code[:k+1])
        j=k
        n = len(code)
        for i in range(n):
            cursum-=code[i]
            res.append(cursum)
            j+=1
            if j>=n:
                j=0
            cursum+=code[j]

        if rev:
            res.reverse()
            

        return res