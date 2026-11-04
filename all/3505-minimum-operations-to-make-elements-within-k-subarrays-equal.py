'''
2026/11/04 daily challenge

sliding window + min/max heaps + math + dynamic programming approach

learnt from official editorial 1:
https://leetcode.com/problems/minimum-operations-to-make-elements-within-k-subarrays-equal/editorial/#approach-1-sliding-window--two-heaps--mathematics--dynamic-programming
'''


import collections
import heapq


class Solution:
    def minOperations(self, nums: List[int], x: int, k: int) -> int:
        n = len(nums)
        left = []  # max heap
        right = []  # min heap
        delayed = collections.defaultdict(int)
        lsize = rsize = 0
        lsum = rsum = 0
        ops = [0] * n

        def prune(h, sign):
            while h and delayed[sign * h[0]]:
                delayed[sign * h[0]] -= 1
                heapq.heappop(h)

        def balance():
            nonlocal lsize, rsize, lsum, rsum
            if lsize > rsize + 1:
                v = -heapq.heappop(left)
                heapq.heappush(right, v)
                rsum += v
                rsize += 1
                lsum -= v
                lsize -= 1
                prune(left, -1)
            elif rsize > lsize:
                v = heapq.heappop(right)
                heapq.heappush(left, -v)
                lsum += v
                lsize += 1
                rsum -= v
                rsize -= 1
                prune(right, 1)

        for i, val in enumerate(nums):
            if not left or val <= -left[0]:
                heapq.heappush(left, -val)
                lsize += 1
                lsum += val
            else:
                heapq.heappush(right, val)
                rsize += 1
                rsum += val
            balance()

            if i >= x:
                j = nums[i - x]
                delayed[j] += 1
                if j <= -left[0]:
                    lsize -= 1
                    lsum -= j
                    if j == -left[0]:
                        prune(left, -1)
                else:
                    rsize -= 1
                    rsum -= j
                    if j == right[0]:
                        prune(right, 1)
                balance()
            
            if i >= x - 1:
                mid = -left[0]
                ops[i] = rsum - lsum + mid * (lsize - rsize)
        
        dp = [[0] + [float('inf')] * k for _ in range(n)]
        for j in range(1, k + 1):
            if j == 1:
                dp[x - 1][j] = ops[x - 1]
            else:
                dp[j * x - 1][j] = dp[(j - 1) * x - 1][j - 1] + ops[j * x - 1]
        for j in range(1, k + 1):
            for i in range(j * x, n):
                dp[i][j] = min(dp[i - x][j - 1] + ops[i], dp[i - 1][j])

        return dp[-1][-1]

