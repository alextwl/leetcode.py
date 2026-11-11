'''
2026/11/11 daily challenge

greedy method approach
'''


class Solution:
    def minimumCost(self, cost1: int, cost2: int, costBoth: int, need1: int, need2: int) -> int:
        if cost1 + cost2 <= costBoth:
            return cost1 * need1 + cost2 * need2

        cnt3 = min(need1, need2)
        ans = cnt3 * costBoth
        need1 -= cnt3
        need2 -= cnt3

        if need1 > 0:
            ans += need1 * min(cost1, costBoth)
        elif need2 > 0:
            ans += need2 * min(cost2, costBoth)

        return ans

