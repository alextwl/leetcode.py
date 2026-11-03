'''
2026/11/03 daily challenge

make all elements equal to the maximum

similar to problem 453.
'''


class Solution:
    def minMoves(self, nums: List[int]) -> int:
        return max(nums) * len(nums) - sum(nums)

