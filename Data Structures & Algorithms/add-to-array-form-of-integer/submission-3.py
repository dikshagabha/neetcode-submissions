class Solution:
    def addToArrayForm(self, num: List[int], k: int) -> List[int]:
        i = len(num)-1
        carry = 0
        while i>=0 and (carry!=0 or k!=0):
            num[i] = num[i]+carry+k%10
            #print(num)
            if num[i]>9:
                carry = num[i]//10
                num[i] = num[i]%10
            else:
                carry=0
            k = k//10
            i-=1
        #print(num, carry, k)
        if carry>0:
            res = [carry]
            res.extend(num)
            return res
        if k>0:
            res = []
            while k:
                res.append(k%10)
                k//=10
            res.reverse()
            res.extend(num)
            return res
        return num


