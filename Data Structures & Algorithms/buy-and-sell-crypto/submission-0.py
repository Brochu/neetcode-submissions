class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        result = 0

        buy_price = prices[0]
        for i in range(1, len(prices)):
            buy_price = min(buy_price, prices[i])
            result = max(result, (prices[i] - buy_price))

        return result