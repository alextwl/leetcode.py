'''
2026/11/24 daily challenge

math + sliding window approach
'''


import math


class Solution:
    def maxLength(self, nums: List[int]) -> int:
        n = len(nums)
        prod = 1
        left = 0
        max_len = 2

        for right, rval in enumerate(nums):
            while math.gcd(prod, rval) > 1:
                # shrink to make gcd(window) == 1
                prod = prod // nums[left]
                left += 1
            # so we have lcm(window) * 1 == product(window)
            prod = prod * rval
            max_len = max(max_len, right - left + 1)

        return max_len

