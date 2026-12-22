class Solution:
    def maxProfit(self, prices: List[int]) -> int:

        max_profit = 0
        left = 0
        right = left + 1

        while right < len(prices):
            if prices[right] > prices[left]:
                curr_profit = prices[right] - prices[left]
                max_profit = max(max_profit, curr_profit)
            else:
                left = right
            right += 1


        return max_profit


        