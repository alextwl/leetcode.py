'''
2026/12/14 daily challenge

prefix sums approach

Runtime=4582ms, Beats 5.60%
'''


class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        m, n = len(grid), len(grid[0])

        # build prefix sums
        pfx = [[0] * (n + 1) for _ in range(m + 1)]
        for i, row in enumerate(grid):
            for j, cell in enumerate(row):
                pfx[i + 1][j + 1] += pfx[i + 1][j] + cell

        def get_pyramid(i, j, inverse_flag):
            if inverse_flag:
                dx, dy = -1, 1
            else:
                dx, dy = 1, 1

            lv = 1
            while 0 < (x := i + dx * lv) <= m and (y := j + dy * lv) <= n:
                left = y - 2 * lv - 1
                right = y
                if pfx[x][right] - pfx[x][left] != lv * 2 + 1:
                    break
                lv += 1
            return lv - 1

        ans = 0
        for i in range(m):
            for j in range(1, n - 1):
                if grid[i][j]:
                    # count both upright pyramids & inverse pyramids
                    ans += get_pyramid(i + 1, j + 1, False) + get_pyramid(i + 1, j + 1, True)
        return ans

