'''
2026/11/10 daily challenge

dynamic programming approach
'''


class Solution:
    def climbStairs(self, n: int, costs: List[int]) -> int:
        dp0 = dp1 = dp2 = 0
        for v in costs:
            dp0, dp1, dp2 = dp1, dp2, (min(dp0 + 9, dp1 + 4, dp2 + 1) + v)
        return dp2

