'''
2025/02/03 daily challenge
2026/11/12 daily challenge

one-pass approach

maximize the length of subarray with running counter.
'''


import itertools


class Solution:
    def longestMonotonicSubarray(self, nums: List[int]) -> int:
        max_len = curr_inc = curr_dec = 1
        for a, b in itertools.pairwise(nums):
            if a > b:
                # decreasing
                curr_inc = 1
                curr_dec += 1
            elif a < b:
                # increasing
                curr_dec = 1
                curr_inc += 1
            else:
                curr_inc = curr_dec = 1
            max_len = max(max_len, curr_inc, curr_dec)
        return max_len

