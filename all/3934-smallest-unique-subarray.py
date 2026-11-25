'''
2026/11/25 daily challenge

binary search + rolling hash (Rabin-Karp algorithm) approach

learnt from official editorial 1:
https://leetcode.com/problems/smallest-unique-subarray/editorial/#approach-1-binary-search-on-the-answer--rolling-hash
'''


import collections


MOD = 1_000_000_007
# polynomial base, a chosen random constant near 10**9
BASE = 911_382_323


class Solution:
    def smallestUniqueSubarray(self, nums: List[int]) -> int:
        n = len(nums)
        h = [0] * (n + 1)  # prefix hashes
        p = [0] * (n + 1)  # prefix powers
        p[0] = 1

        for i, v in enumerate(nums):
            h[i + 1] = (h[i] * BASE + v) % MOD
            p[i + 1] = p[i] * BASE % MOD

        def has_uniq(sublen):
            count = collections.defaultdict(int)
            for left in range(n - sublen + 1):
                right = left + sublen
                k = (h[right] - h[left] * p[sublen] % MOD + MOD) % MOD
                count[k] += 1
            # test if there's an unique subarray
            return 1 in count.values()

        # binary search the length
        lo, hi = 1, n
        while lo < hi:
            mid = lo + (hi - lo) // 2
            if has_uniq(mid):
                # hi length is always valid
                hi = mid
            else:
                lo = mid + 1
        return lo

