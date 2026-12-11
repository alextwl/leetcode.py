'''
2026/12/11 daily challenge

dynamic programming approach
'''


class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        m, n = len(s), len(t)

        if m > n:
            return False

        a = 0  # max number of leading chars of s
               # matched by prefix-t without replacement
        b = 0  # max number of leading chars of s
               # matched by prefix-t with at most 1 replacement

        for c in t:
            if b < m and c == s[b]:
                b = max(a + 1, b + 1)
            else:
                b = max(a + 1, b)

            if a < m and c == s[a]:
                a += 1

        return b >= m

