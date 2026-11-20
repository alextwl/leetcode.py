'''
2026/11/20 daily challenge

sorting + dynamic programming approach
'''


import collections


class Solution:
    def maxSelectedElements(self, nums: List[int]) -> int:
        # dp[v] = the maximum length of consecutive elements ending at value v.
        dp = collections.defaultdict(int)
        ans = 0

        nums.sort()
        for v in nums:
            dp[v + 1] = max(dp[v + 1], dp[v] + 1)
            dp[v] = max(dp[v], dp[v - 1] + 1)
            ans = max(ans, dp[v], dp[v + 1])

        return ans

