'''
2026/12/04 daily challenge

simulation approach
'''


class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        for i, (a, b) in enumerate(zip(s[:len(s) >> 1], s[len(s) - 1:(len(s) >> 1) - 1: -1])):
            if a == b:
                return i
        if len(s) & 1:
            # the central char always meets the criteria
            return len(s) >> 1
        return -1

