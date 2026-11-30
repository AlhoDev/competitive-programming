# 200. Number of Islands
# https://leetcode.com/problems/number-of-islands/
# Topic: Graphs (Grid / DFS)

class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        visited = {}

        def dfs(start, grid):
            pilha = [start]
            visited[start] = True
            diri = [(1, 0), (-1, 0), (0, 1), (0, -1)]
            while pilha:
                l, c = pilha.pop()
                for nl, nc in diri:
                    nl, nc = l + nl, c + nc
                    if 0 <= nl < len(grid) and 0 <= nc < len(grid[0]) \
                    and grid[nl][nc] == '1' and (nl, nc) not in visited:
                        visited[(nl, nc)] = True
                        pilha.append((nl, nc))

        islands = 0
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == '1' and (i, j) not in visited:
                    islands += 1
                    dfs((i, j), grid)

        return islands
