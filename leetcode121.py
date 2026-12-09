# LeetCode 121. Best Time to Buy and Sell Stock
# Walk through the prices once. If I sell today, the best buy price is the
# cheapest price before today, so keep track of the cheapest price so far.
# Time O(n), space O(1). This is the optimal solution.
# To submit: copy only class Solution.

from typing import List


class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        smallest = prices[0]  # cheapest price seen so far
        best = 0  # most money made so far
        for price in prices:
            profit = price - smallest  # money made if I sell today
            if profit > best:
                best = profit
            if price < smallest:  # today is cheaper: remember it
                smallest = price
        return best


print(Solution().maxProfit([7, 1, 5, 3, 6, 4]))  # should print: 5
print(Solution().maxProfit([7, 6, 4, 3, 1]))     # should print: 0
print(Solution().maxProfit([2, 9, 1, 3]))        # should print: 7
