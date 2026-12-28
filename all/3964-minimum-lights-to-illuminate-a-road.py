'''
2026/12/28 daily challenge

difference array + greedy method approach

learnt from official editorial:
https://leetcode.com/problems/minimum-lights-to-illuminate-a-road/editorial/#approach-difference-array--greedy
'''


class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        diff = [0] * (n + 1)

        for i, v in enumerate(lights):
            if v:
                # from max(0, i - v) to min(n - 1, i + v) inclusive
                diff[max(0, i - v)] += 1  # inclusive
                diff[min(n, i + v + 1)] -= 1  # exclusive

        # let the last dummy light always on
        diff[-1] += 1

        curr_diff = 0
        sublen = 0
        ans = 0
        for dv in diff:
            curr_diff += dv
            if curr_diff > 0:
                # each extra bulb covers at most 3 consecutive positions,
                # at least ceil(sublen / 3) lights required
                ans += (sublen + 2) // 3
                sublen = 0
            else:
                sublen += 1

        return ans

