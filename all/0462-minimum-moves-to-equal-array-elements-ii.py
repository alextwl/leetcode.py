'''
2026/11/02 daily challenge

find the median by sorting
'''


class Solution:
    def minMoves2(self, nums: list[int]) -> int:
        arr = sorted(nums)
        median = arr[len(nums) >> 1]
        return sum(abs(v - median) for v in nums)

