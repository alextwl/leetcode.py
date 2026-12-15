'''
2024/04/20 daily challenge
2026/12/15 daily challenge

depth first search approach (recursion ver)
'''


class Solution:
    def findFarmland(self, land: List[List[int]]) -> List[List[int]]:
        m, n = len(land), len(land[0])

        def dfs(x, y, rec_coords=None):
            if not (0 <= x < m and 0 <= y < n):
                return None

            if land[x][y] != 1:
                return None

            if not rec_coords:
                rec_coords = [x, y, x, y]

            land[x][y] = 2  # visited

            rec_coords[0] = min(rec_coords[0], x)  # top-left x
            rec_coords[1] = min(rec_coords[1], y)  # top-left y
            rec_coords[2] = max(rec_coords[2], x)  # bottom-right x
            rec_coords[3] = max(rec_coords[3], y)  # bottom-right y

            for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                dx += x
                dy += y
                dfs(dx, dy, rec_coords)

            return rec_coords

        ans = []

        for i in range(m):
            for j in range(n):
                if (rec := dfs(i, j)) is not None:
                    ans.append(rec)

        return ans


'''
greedy method approach

assume each cell is top left corner of a rectangle,
and mark/visit all cells within the rectangle.
'''


class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        m, n = len(land), len(land[0])

        ans = []
        for i, row in enumerate(land):
            for j in range(n):
                if row[j]:
                    x, y = i, j
                    # mark/visit all cells in the current rectangle
                    while x < m and land[x][j]:
                        y = j
                        while y < n and land[x][y]:
                            land[x][y] = 0
                            y += 1
                        x += 1
                    ans.append([i, j, x - 1, y - 1])
        return ans

