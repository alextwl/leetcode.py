'''
2026/11/26 daily challenge

simulation approach
'''


class Solution:
    def canAliceWin(self, n: int) -> bool:
        k = 10
        while n and n >= k:
            n -= k
            k -= 1

        if k == 0:
            # bob wins
            return False

        return k & 1 == 1

