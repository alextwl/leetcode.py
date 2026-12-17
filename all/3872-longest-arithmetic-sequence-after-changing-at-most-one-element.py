'''
2026/12/17 daily challenge

prefix and suffix decomposition approach

learnt from official editorial:
https://leetcode.com/problems/longest-arithmetic-sequence-after-changing-at-most-one-element/editorial/#approach-prefix-and-suffix-decomposition
'''


import itertools


class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)
        ans = 1

        # find the longest arithmetic sequence (subarray) without changes
        pfx = [[1, 0] for _ in range(n)]  # pfx[subarray ending at i] = [max sublen, diff]
        for i, (v0, v1) in enumerate(itertools.pairwise(nums), start=1):
            diff = v1 - v0
            pfx[i] = [pfx[i - 1][0] + 1 if pfx[i - 1][1] == diff else 2, diff]
            ans = max(ans, pfx[i][0])

        # shortcut
        if ans == n:
            return n

        # modify one element anyway, append to current longest.
        ans += 1

        # suffix: find the longest starting at i
        sfx = [[1, 0] for _ in range(n)]
        for i in range(n - 2, -1, -1):
            diff = nums[i + 1] - nums[i]
            sfx[i] = [sfx[i + 1][0] + 1 if sfx[i + 1][1] == diff else 2, diff]

        # maximize the length by cases
        for i in range(1, n - 1):
            # v2 - v0, try to modify v1 later
            diff = nums[i + 1] - nums[i - 1]
            if diff & 1:
                # the difference between 2 elements with a center gap should be even,
                # or it's not an arithmetic sequence.
                continue

            diff = diff >> 1

            # ..., left subarray pfx[i - 1], a gap to be changed, right subarray sfx[i + 1], ...
            if pfx[i - 1][1] == diff:
                ans = max(ans, pfx[i - 1][0] + 2)
            if sfx[i + 1][1] == diff:
                ans = max(ans, sfx[i + 1][0] + 2)
            if pfx[i - 1][1] == diff and sfx[i + 1][1] == diff:
                ans = max(ans, pfx[i - 1][0] + sfx[i + 1][0] + 1)

        return ans

