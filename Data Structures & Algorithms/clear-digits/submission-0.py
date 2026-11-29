class Solution:
    def clearDigits(self, s: str) -> str:
        cur = []
        for i in s:
            if ord(i)>=48 and ord(i)<=57 and len(cur):
                cur.pop()
                continue
            cur.append(i)

        return ''.join(cur)
        
