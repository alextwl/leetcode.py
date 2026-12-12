'''
2026/12/12 daily challenge

greedy method approach

find the product of 1st largest abs, 2nd largest abs,
and 10**5 (replacing any smaller element.)
'''


class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        max1 = max2 = -1
        for v in map(abs, nums):
            if v >= max1:
                max1, max2 = v, max1
            elif v > max2:
                max2 = v
        return max1 * max2 * 100_000

