class Solution:
    def numOfSubarrays(self, arr: List[int], k: int, threshold: int) -> int:
        
        
       
        avg = sum(arr[:k])
        res=0 if avg<threshold*k else 1
        for r in range(k, len(arr)):
            l = r-k
            avg += arr[r]
            avg -= arr[l]
            if avg>=threshold*k:
                res+=1

        return res