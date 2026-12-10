'''
2026/12/10 daily challenge

build conversion table in reversed order approach
'''


class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        conv = dict()
        for u, v in reversed(operations):
            conv[u] = conv.get(v, v)
        return [conv.get(v, v) for v in nums]

