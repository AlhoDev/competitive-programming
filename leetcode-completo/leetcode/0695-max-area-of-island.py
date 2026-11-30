# 695. Max Area of Island
# https://leetcode.com/problems/max-area-of-island/
# Topic: Graphs (Grid / DFS)

class Solution:
    def maxAreaOfIsland(self, grid: list[list[int]]) -> int:
        m, n = len(grid), len(grid[0])
        dirs = ((1, 0), (-1, 0), (0, 1), (0, -1))
        max_area = 0

        for i in range(m):
            for j in range(n):
                if grid[i][j] == 1:
                    grid[i][j] = 0
                    stack = [(i, j)]
                    area = 1

                    while stack:
                        l, c = stack.pop()
                        for dl, dc in dirs:
                            nl, nc = l + dl, c + dc
                            if 0 <= nl < m and 0 <= nc < n and grid[nl][nc] == 1:
                                grid[nl][nc] = 0
                                stack.append((nl, nc))
                                area += 1

                    if area > max_area:
                        max_area = area

        return max_area
