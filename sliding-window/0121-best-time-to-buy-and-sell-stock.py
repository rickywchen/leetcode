"""
121. Best Time to Buy and Sell Stock (Easy)
https://leetcode.com/problems/best-time-to-buy-and-sell-stock/

Idea: Start with min_price as the first day's price and best profit as 0.
Loop through the days:
- if today's price is lower than min_price, update min_price
- work out the profit if I sold today: price - min_price
- if that profit is bigger than best, update best
The cheapest price so far is always the best day to have bought.

Time:  O(n)  - one pass through the prices
Space: O(1)  - only two variables (min_price, best), however many days there are
"""
from typing import List


class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        min_price = prices[0]   # cheapest price seen so far (best day to have bought)
        best = 0                # best profit found so far

        for price in prices:
            # TODO 1: if today's price is cheaper than min_price, update min_price
            if price < min_price:
                min_price = price

            # TODO 2: work out the profit if we sold today (bought at min_price)
            profit = price - min_price

            # TODO 3: if that profit is bigger than best, update best
            if profit > best:
                best = profit

        return best


# ---- quick tests: run this file with  python sliding-window/0121-best-time-to-buy-and-sell-stock.py ----
if __name__ == "__main__":
    tests = [
        ([7, 1, 5, 3, 6, 4], 5),
        ([7, 6, 4, 3, 1], 0),
        ([2, 4, 1], 2),
        ([1], 0),
        ([3, 2, 6, 1, 4], 4),
    ]
    for prices, expected in tests:
        result = Solution().maxProfit(prices)
        mark = "OK  " if result == expected else "FAIL"
        print(f"{mark} maxProfit({prices}) = {result}  (expected {expected})")
