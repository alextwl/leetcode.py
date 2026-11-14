'''
2026/11/14 daily challenge

brute force approach

calculate all subarrays' sums.
'''


class Solution:
    def minimumSumSubarray(self, nums: List[int], l: int, r: int) -> int:
        n = len(nums)

        ans = float('inf')

        for left in range(len(nums)):
            if left + l > n:
                break
            curr_sum = 0
            for right in range(left, left + l):
                curr_sum += nums[right]
            if curr_sum > 0:
                ans = min(ans, curr_sum)
            for right in range(left + l, min(n, left + r)):
                curr_sum += nums[right]
                if curr_sum > 0:
                    ans = min(ans, curr_sum)
        if ans == float('inf'):
            return -1
        return ans

