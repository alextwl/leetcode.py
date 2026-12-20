'''
2026/12/20 daily challenge

monotonic stack approach
'''


class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        n = len(nums)
        stack = []  # monotonic stack of nums indexes
        ans = 0

        # sum(all min)
        for right in range(n + 1):
            while stack and (right == n or nums[stack[-1]] >= nums[right]):
                mid = stack.pop()
                if stack:
                    left = stack[-1]
                else:
                    left = -1
                ans -= nums[mid] * (mid - left) * (right - mid)  # nums[mid] * min_time[mid]
            stack.append(right)

        stack = []
        # sum(all max)
        for right in range(n + 1):
            while stack and (right == n or nums[stack[-1]] <= nums[right]):
                mid = stack.pop()
                if stack:
                    left = stack[-1]
                else:
                    left = -1
                ans += nums[mid] * (mid - left) * (right - mid)
            stack.append(right)

        return ans

