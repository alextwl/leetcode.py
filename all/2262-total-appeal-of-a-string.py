'''
2026/12/23 daily challenge

contribution method approach

learnt from official editorial 1:
https://leetcode.com/problems/total-appeal-of-a-string/editorial/#approach-1-contribution-method
'''


ASCII_A = ord('a')


class Solution:
    def appealSum(self, s: str) -> int:
        n = len(s)
        pos = [-1] * 26  # the last seen position of alphabets
        ans = 0

        for i, v in enumerate(map(ord, s)):
            v -= ASCII_A
            # contribute to subarrays extended from previous
            # without current char. (subarrays started after pos[v])
            ans += (i - pos[v]) * (n - i)
            pos[v] = i

        return ans

