'''
2026/12/21 daily challenge

dynamic programming + depth first search approach

Runtime=1058ms, Beats 9.88%
'''


import functools


class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        m, n = len(s1), len(s2)

        @functools.cache
        def dfs(i, j, diff):
            if i == m and j == n:
                return diff == 0
            # expand every way of s1[i:]
            if i < m and s1[i].isdigit():
                k_val = []
                for k in range(i + 1, min(i + 3, m) + 1):
                    if s1[i:k].isdigit():
                        k_val.append((k, int(s1[i:k])))
                return any(dfs(k, j, diff + val) for k, val in k_val)
            # expand every way of s2[j:]
            if j < n and s2[j].isdigit():
                k_val = []
                for k in range(j + 1, min(j + 3, n) + 1):
                    if s2[j:k].isdigit():
                        k_val.append((k, int(s2[j:k])))
                return any(dfs(i, k, diff - val) for k, val in k_val)
            if diff < 0:
                if i >= m:
                    return False
                # a char of s1 inserted into s2's number part
                return dfs(i + 1, j, diff + 1)
            if diff > 0:
                if j >= n:
                    return False
                # a char of s2 inserted into s1's number part
                return dfs(i, j + 1, diff - 1)

            # chars from s1 & s2 match, iterate next pair.
            return i < m and j < n and s1[i] == s2[j] and dfs(i + 1, j + 1, 0)

        return dfs(0, 0, 0)

