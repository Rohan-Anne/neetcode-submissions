class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        if len(prices) == 1: return 0
        # you want to find the minimum value and the maximum value AFTER that minimum value
        maxProfit = 0
        start = 0
        end = 1
        maxProfit = 0
        while end < len(prices):
            currentProfit = prices[end] - prices[start]
            if currentProfit > maxProfit:
                maxProfit = currentProfit
            if prices[end] < prices[start]:
                start = end
            end += 1
        return maxProfit
            


        