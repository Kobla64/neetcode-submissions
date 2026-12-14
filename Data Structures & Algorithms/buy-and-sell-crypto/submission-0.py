class Solution:
    def maxProfit(self, prices: List[int]) -> int:

        max_profit = 0

        profit = 0

        buy = 0 




        # profit = sell - buy 
        
        for i,price in enumerate(prices):

            buy = price 

            

            for j in range(i,len(prices)): 

                new_profit = prices[j] - buy 

                max_profit = max(max_profit, new_profit)
        
        return max_profit 




                