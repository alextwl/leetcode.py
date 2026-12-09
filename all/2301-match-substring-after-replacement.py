'''
2026/12/9 daily challenge

hash set + brute force approach
'''


import collections


class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        m, n = len(s), len(sub)
        n1 = n - 1

        c2c = collections.defaultdict(set)
        for old, new in mappings:
            c2c[old].add(new)

        for i in range(m - n + 1):
            for j in range(n):
                target = s[i + j]
                if target != sub[j] and \
                        target not in c2c[sub[j]]:
                    break
                if j == n1:
                    return True

        return False

