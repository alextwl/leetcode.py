'''
2026/12/13 daily challenge

simulation approach
'''


ASCII_A = ord('a')
ASCII_0 = ord('0')


class Solution:
    def replaceDigits(self, s: str) -> str:
        it = enumerate(s)
        stack = [next(it)[1]]
        for i, c in it:
            if i & 1:
                # odd
                rep = chr(ASCII_A + (ord(stack[-1]) - ASCII_A + ord(c) - ASCII_0) % 26)
                stack.append(rep)
            else:
                stack.append(c)
        return ''.join(stack)

