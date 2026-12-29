class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        cheapest_price = float('inf')
        max_profits = 0
        for right in range(len(prices)):
            cheapest_price = min(prices[right], cheapest_price)
            max_profits = max(max_profits, prices[right] - cheapest_price)
        return max_profits