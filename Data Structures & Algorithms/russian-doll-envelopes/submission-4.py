class Solution:
    def maxEnvelopes(self, envelopes: List[List[int]]) -> int:

        envelopes.sort(key = lambda x: (x[0], -x[1]))
        # i=0
        n = len(envelopes)
        # final_sort = []
        # while i<n:
        #     j=i
        #     t = []
        #     while j<n and envelopes[j][0]==envelopes[i][0]:
        #         t.append( envelopes[j]) 
        #         j+=1

        #     sorted_data = sorted(t, key=lambda x: -x[1])
        #     final_sort.extend(sorted_data)
        #     i=j
       
        dp = [1]*n
        for i in range(n):
            for j in range(i):
                if envelopes[j][1]< envelopes[i][1]:
                    dp[i] = max(dp[i], dp[j]+1)
            
        return max(dp)

        