class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        min_price = float('inf')
        max_profit = 0
        for right in range(len(prices)):
            min_price = min(prices[right], min_price)
            max_profit = max(prices[right] - min_price, max_profit)
        return max_profit
        