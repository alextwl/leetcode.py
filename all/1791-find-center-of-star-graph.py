'''
2024/06/27 daily challenge
2026/12/31 daily challenge

set approach
'''


class Solution:
    def findCenter(self, edges: List[List[int]]) -> int:
        seen = set()

        for u, v in edges:
            if u in seen:
                return u
            seen.add(u)
            if v in seen:
                return v
            seen.add(v)

        return -1  # undefined


'''
counter approach
'''


class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        ctr = [0] * (len(edges) + 2)  # degree counter

        for u, v in edges:
            ctr[u] += 1
            ctr[v] += 1
            # the problem says there's only one center node,
            # so a node having more than one edge is the center.
            if ctr[u] > 1:
                return u
            if ctr[v] > 1:
                return v

        return -1  # undefined


'''
greedy method approach

the first two (any two) edges must share a center node.
'''


class Solution:
    def findCenter(self, edges: List[List[int]]) -> int:
        return edges[0][0] if edges[0][0] in edges[1] else edges[0][1]

