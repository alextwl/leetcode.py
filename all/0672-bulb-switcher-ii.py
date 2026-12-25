'''
2026/12/25 daily challenge

reduce search space approach

learnt from official editorial 1:
https://leetcode.com/problems/bulb-switcher-ii/editorial/#approach-1-reduce-search-space-accepted
'''


# 4**M operation sequences
SEQS = [(0, 0, 0, 0), (0, 0, 0, 1), (0, 0, 1, 0), (0, 0, 1, 1),
        (0, 1, 0, 0), (0, 1, 0, 1), (0, 1, 1, 0), (0, 1, 1, 1),
        (1, 0, 0, 0), (1, 0, 0, 1), (1, 0, 1, 0), (1, 0, 1, 1),
        (1, 1, 0, 0), (1, 1, 0, 1), (1, 1, 1, 0), (1, 1, 1, 1)]


class Solution:
    def flipLights(self, n: int, presses: int) -> int:
        seen = set()
        for v0, v1, v2, v3 in SEQS:
            vsum = v0 + v1 + v2 + v3
            if vsum & 1 == presses & 1 and vsum <= presses:
                bulbs = []
                for i in range(min(n, 3)):
                    light = 1 ^ v0
                    light ^= v1 and i % 2
                    light ^= v2 and i % 2 == 0
                    light ^= v3 and i % 3 == 0
                    bulbs.append(light)
                seen.add(tuple(bulbs))
        return len(seen)

