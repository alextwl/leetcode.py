'''
2026/11/27 daily challenge

dynamic programming (0-1 knapsack) approach

learnt from official editorial:
https://leetcode.com/problems/maximum-number-of-items-from-sale-i/editorial/#approach-dynamic-programming-0-1-knapsack
'''


# pre-compute all factors
FACTORS = [{1} for i in range(1501)]
for i in range(2, 1501):
    for j in range(i, 1501, i):
        FACTORS[j].add(i)


class Solution:
    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:
        dp = [0] * (budget + 1)
        min_price = min(x for _, x in items)

        for factor_i, price_i in items:
            count = sum(factor_i in FACTORS[factor_j] for factor_j, _ in items)

            for j in range(budget, price_i - 1, -1):
                dp[j] = max(dp[j], dp[j - price_i] + count)

        return max(dp[j] + (budget - j) // min_price for j in range(budget + 1))

