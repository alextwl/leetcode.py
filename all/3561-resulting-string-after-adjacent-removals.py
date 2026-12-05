'''
2026/12/05 daily challenge

stack approach
'''


ASCII_A = ord('a')
ASCII_Z = ord('z')


class Solution:
    def resultingString(self, s: str) -> str:
        stack = []
        for v in map(ord, s):
            if stack and (abs(stack[-1] - v) == 1 or \
                          (stack[-1] == ASCII_A and v == ASCII_Z) or \
                          (stack[-1] == ASCII_Z and v == ASCII_A)):
                stack.pop()
            else:
                stack.append(v)
        return ''.join(map(chr, stack))

