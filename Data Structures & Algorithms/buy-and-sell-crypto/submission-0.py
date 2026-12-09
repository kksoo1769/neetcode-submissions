class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        result = 0
        min_price = 100  # 현재까지의 최솟값
        for i in range(1, len(prices)):
            min_price = min(min_price, prices[i - 1])
            diff = prices[i] - min_price
            if diff > 0:
                result = max(result, diff)
            
        return result