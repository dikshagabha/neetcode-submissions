class Solution:
    def findMaximizedCapital(self, k: int, w: int, profits: List[int], capital: List[int]) -> int:
        
        l = []
        heapq.heapify(l)
        for i in range(len(profits)):
            heapq.heappush(l, (capital[i], profits[i]))
        max_profit = []
        heapq.heapify(max_profit)
        for _ in range(k):

            while l and l[0][0]<=w:
                curcap, curprofit = heapq.heappop(l)
                heapq.heappush(max_profit, -curprofit)
            
            if len(max_profit)==0:
                continue
            w+= - heapq.heappop(max_profit)
        return w



       # if k==0 or len(capital)==0:
        #     return w
        
        # res = w 
        # for i in range((len(capital))):
        #     if capital[i]<=w:
        #         res=max(res,
        #         self.findMaximizedCapital(
        #             k-1, w+profits[i],
        #             profits[:i]+profits[i+1:], capital[:i]+capital[i+1:]
        #         ))

        return res