'''
2026/11/16 daily challenge

simulation approach
'''


class Solution:
    def digitSum(self, s: str, k: int) -> str:
        while len(s) > k:
            groups = []
            cnt = 0
            digit_sum = 0
            for d in map(int, s):
                digit_sum += d
                cnt += 1
                if cnt == k:
                    groups.append(str(digit_sum))
                    digit_sum = 0
                    cnt = 0
            if cnt:
                groups.append(str(digit_sum))
            s = ''.join(groups)
        return s


