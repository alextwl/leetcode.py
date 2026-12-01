'''
2026/12/01 daily challenge

inclusion-exclusion principle + binary search approach

learnt from official editorial:
https://leetcode.com/problems/ugly-number-iii/editorial/#approach-binary-search--inclusion-exclusion-principle
'''


import math


class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        # common multiples of two numbers counted twice,
        # shall remove duplicate counts.
        lcm_ab = math.lcm(a, b)
        lcm_ac = math.lcm(a, c)
        lcm_bc = math.lcm(b, c)
        # common multiples of three numbers excessively removed once,
        # shall recover its counts.
        lcm_abc = math.lcm(lcm_ab, c)

        left, right = 1, 2_000_000_000
        while left < right:
            mid = (left + right) >> 1
            # inclusion-exclusion
            mid_count = (mid // a + mid // b + mid // c -
                         mid // lcm_ab - mid // lcm_ac - mid // lcm_bc +
                         mid // lcm_abc)
            if mid_count >= n:
                right = mid
            else:
                left = mid + 1
        return left

