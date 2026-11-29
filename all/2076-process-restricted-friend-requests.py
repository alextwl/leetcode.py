'''
2026/11/29 daily challenge

Union-find + exhatustive method approach

Runtime=1424ms, Beats 58.39%
'''


class Solution:
    def friendRequests(self, n: int, restrictions: list[list[int]], requests: list[list[int]]) -> list[bool]:
        # Union-find structure
        parent = list(range(n))
        rank = [1] * n

        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        def union(x, y):
            nonlocal parent, rank
            x, y = find(x), find(y)
            if x == y:
                # already in the same component
                return
            if rank[x] < rank[y]:
                x, y = y, x
            parent[y] = x
            rank[x] += rank[y]
            return

        ans = []
        for u, v in requests:
            u, v = find(u), find(v)
            if u == v:
                # already have friendship.
                ans.append(True)
            else:
                in_blacklist = False
                # exhaustively check all possible blacklisted connections
                for b0, b1 in restrictions:
                    b0, b1 = find(b0), find(b1)
                    if (u == b0 and v == b1) or (u == b1 and v == b0):
                        in_blacklist = True
                        break
                if in_blacklist:
                    ans.append(False)
                else:
                    union(u, v)
                    ans.append(True)
        return ans

