'''
2026/11/06 daily challenge

sorting + sliding window approach

learnt from official editorial:
https://leetcode.com/problems/count-zero-request-servers/editorial/#approach-sorting-and-sliding-window
'''


class Solution:
    def countServers(self, n: int, logs: List[List[int]], x: int, queries: List[int]) -> List[int]:
        m = len(logs)
        logs.sort(key=lambda v: v[1])
        q_id = sorted((q, i) for i, q in enumerate(queries))
        cnt = [0] * (n + 1)
        ans = [0] * len(queries)
        left = right = actives = 0

        for q, i in q_id:
            while right < m and logs[right][1] <= q:
                j = logs[right][0]
                if cnt[j] == 0:
                    actives += 1
                cnt[j] += 1
                right += 1
            while left < right and logs[left][1] < q - x:
                j = logs[left][0]
                cnt[j] -= 1
                if cnt[j] == 0:
                    actives -= 1
                left += 1
            ans[i] = n - actives

        return ans

