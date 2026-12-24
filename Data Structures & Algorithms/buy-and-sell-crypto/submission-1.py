class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        max_profit = 0

        min_left_index = 0
        max_right_index = 1

        while max_right_index < len(prices):
            profit = prices[max_right_index] - prices[min_left_index] 

            if profit > max_profit:
                max_profit = profit

            if prices[min_left_index] > prices[max_right_index]:
                min_left_index = max_right_index
                
            max_right_index += 1


        return max_profit