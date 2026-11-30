# 1267. Count Servers that Communicate
# https://leetcode.com/problems/count-servers-that-communicate/
# Topic: Matrix / Counting

class Solution:
    def countServers(self, grid: list[list[int]]) -> int:

        row_servers = [0] * len(grid)
        column_servers = [0] * len(grid[0])

        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == 1:
                    row_servers[i] += 1
                    column_servers[j] += 1
        total = 0

        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == 1:
                    if row_servers[i] > 1 or column_servers[j] > 1:
                        total += 1
        return total
