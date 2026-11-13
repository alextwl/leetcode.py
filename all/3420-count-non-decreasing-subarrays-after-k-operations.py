'''
2026/11/13 daily challenge

sliding window + max heap + monotonic stack approach

learnt from official editorial:
https://leetcode.com/problems/count-non-decreasing-subarrays-after-k-operations/editorial/#approach-sliding-window
'''


import heapq


class Solution:
    def countNonDecreasingSubarrays(self, nums: List[int], k: int) -> int:
        n = len(nums)
        ops = 0
        h = []  # max heap: window maximum
        cnt = [[] for _ in range(n)]
        pos = [n] * n
        stack = []  # decreasing monotonic stack

        ans = 0
        left = 0
        for right, rval in enumerate(nums):
            while stack and rval >= nums[stack[-1]]:
                pos[stack[-1]] = right
                stack.pop()

            if stack:
                cnt[stack[-1]].append(right)
            stack.append(right)

            heapq.heappush(h, (-rval, right))
            ops += max(0, -h[0][0] - rval)
            # min ops exceeded, shrink the window
            while ops > k:
                for i in cnt[left]:
                    ops -= (nums[left] - nums[i]) * (min(pos[i], right + 1) - i)
                left += 1

            while h and h[0][1] < left:
                heapq.heappop(h)
            
            ans += right - left + 1

        return ans

