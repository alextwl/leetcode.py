'''
2026/11/07 daily challenge

priority queue (min heap) approach

learnt from official editorial:
https://leetcode.com/problems/process-tasks-using-servers/editorial/#approach-priority-queues
'''


import heapq


class Solution:
    def assignTasks(self, servers: list[int], tasks: list[int]) -> list[int]:
        busy = list()
        idle = [(w, i) for i, w in enumerate(servers)]
        heapq.heapify(idle)

        ts = 0

        def release():
            while busy and busy[0][0] <= ts:
                idx = heapq.heappop(busy)[1]
                heapq.heappush(idle, (servers[idx], idx))

        ans = list()
        for i, task in enumerate(tasks):
            ts = max(ts, i)
            release()
            if not idle:
                ts = busy[0][0]
                release()

            idx = heapq.heappop(idle)[1]
            ans.append(idx)
            heapq.heappush(busy, (ts + task, idx))

        return ans

