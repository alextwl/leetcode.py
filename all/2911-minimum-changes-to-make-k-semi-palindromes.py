'''
2026/11/17 daily challenge

pre-compute segment costs + bottom-up dynamic programming approach

learnt from official editorial 2:
https://leetcode.com/problems/minimum-changes-to-make-k-semi-palindromes/editorial/#approach-2-bottom-up-dynamic-programming
'''



def segment_cost(s, l, m, factors):
    best = m
    for d in factors[m]:
        groups = m // d
        changes = 0
        for offset in range(d):
            for t in range(groups >> 1):
                if s[l + offset + t * d] != s[l + offset + (groups -1 - t) * d]:
                    changes += 1
        best = min(best, changes)
    return best


class Solution:
    def minimumChanges(self, s: str, k: int) -> int:
        n = len(s)

        # precompute divisors and segment cost
        factors = [[] for _ in range(n + 1)]
        for d in range(1, n // 2 + 1):
            for m in range(d * 2, n + 1, d):
                factors[m].append(d)
        cost = [[0] * n for _ in range(n)]
        for l in range(n - 1):
            for r in range(l + 1, n):
                cost[l][r] = segment_cost(s, l, r - l + 1, factors)

        # bottom-up dp
        prev = [cost[start][n - 1] for start in range(n)]
        for seg in range(2, k + 1):
            curr = [n] * n
            limit = n - 1 - 2 * (seg - 1)
            for start in range(n - 2 * seg + 1):
                curr[start] = min(cost[start][e] + prev[e + 1] for e in range(start + 1, limit + 1))
            prev = curr
        return prev[0]

