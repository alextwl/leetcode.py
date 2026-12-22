'''
2026/12/22 daily challenge

counter + sorting approach
'''


import collections


class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        ctr = collections.Counter(s)
        return sum(x[1] for x in ctr.most_common()[k:])

