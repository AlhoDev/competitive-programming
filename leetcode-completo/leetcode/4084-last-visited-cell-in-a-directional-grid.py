# 4084. Last Visited Cell in a Directional Grid
# https://leetcode.com/problems/last-visited-cell-in-a-directional-grid/
# Topic: Simulation (Grid)

class Solution:
    def lastVisitedCell(self, grid: list[list[str]]) -> list[int]:
        visitados = set()
        atual = (0,0)
        linhas = len(grid) - 1
        colunas = len(grid[0]) - 1
        visitados.add(atual)

        while True:
            r, c = atual
            movement = grid[r][c]
            if movement == 'R':
                new_cell = (r, c+1)
            elif movement == 'L':
                new_cell = (r, c-1)
            elif movement == 'U':
                new_cell = (r-1, c)
            else:
                new_cell = (r+1, c)

            nr, nc = new_cell

            if new_cell not in visitados:
                if 0 <= nr <= linhas and 0 <= nc <= colunas:
                    visitados.add(new_cell)
                    atual = new_cell
                    continue
            break

        return atual
