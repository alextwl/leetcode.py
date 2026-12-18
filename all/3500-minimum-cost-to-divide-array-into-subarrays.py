'''
2026/12/18 daily challenge

dynamic programming + prefix sums approach

learnt from official editorial 1:
https://leetcode.com/problems/minimum-cost-to-divide-array-into-subarrays/editorial/#approach-1-dynamic-programming-with-cost-precomputation
'''


class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)
        pfx = [0] * (n + 1)  # prefix sums of nums
        cpfx = [0] * (n + 1)  # prefix sums of cost
        dp = [0] * (n + 1)

        psum = csum = 0
        for i, (p, c) in enumerate(zip(nums, cost), start=1):
            psum += p
            csum += c
            pfx[i] = psum
            cpfx[i] = csum

        for i in range(1, n + 1):
            min_cost = float('inf')
            for j in range(i):
                min_cost = min(min_cost, dp[j] + pfx[i] * (cpfx[i] - cpfx[j]) + k * (cpfx[-1] - cpfx[j]))
            dp[i] = min_cost

        return dp[-1]

