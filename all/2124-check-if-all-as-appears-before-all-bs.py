'''
2026/11/22 daily challenge

linear search approach
'''


class Solution:
    def checkString(self, s: str) -> bool:
        b_found = False
        for c in s:
            if c == 'a':
                if b_found:
                    return False
            else:
                b_found = True
        return True


'''
built-in search ver
'''


class Solution:
    def checkString(self, s: str) -> bool:
        first_b = s.find('b')
        if first_b == -1:
            return True
        return first_b > s.rfind('a')


'''
oneliner ver

find a counterexample.
'''


class Solution:
    def checkString(self, s: str) -> bool:
        return "ba" not in s

