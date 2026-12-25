class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        dp = {}

        def get_profit(i, canBuy):
            if i>=len(prices):
                return 0
            if (i, canBuy) in dp:
                return dp[(i, canBuy)]
            if canBuy:
                dp[(i,canBuy)] =  max(get_profit(i+1, False)-prices[i],
                           get_profit(i+1, True) )
                
            else:

                dp[(i,canBuy)] = max(get_profit(i+2, True)+prices[i],
                           get_profit(i+1, False) )
            return dp[(i,canBuy)]
        return get_profit(0, True)
