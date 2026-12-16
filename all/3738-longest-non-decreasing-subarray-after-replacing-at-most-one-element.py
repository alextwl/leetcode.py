'''
2026/12/16 daily challenge

dynamic programming approach

space=O(1)
'''


class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)
        ans = 0
        prev_sublen = 0  # a previous subarray's length

        left = 0
        while left < n:
            right = left
            while (r1 := right + 1) < n and nums[right] <= nums[r1]:
                right = r1
            sublen = right - left + 1
            # maximize with current subarray + one replaced elements
            ans = max(ans, min(n, sublen + 1))

            if left and (prev_sublen == 1 or \
                         sublen == 1 or \
                         nums[left - 2] <= nums[left] or \
                         nums[left - 1] <= nums[left + 1]):
                # two consecutive subarrays can be combined
                ans = max(ans, prev_sublen + sublen)
            prev_sublen = sublen
            left = right + 1

        return ans

