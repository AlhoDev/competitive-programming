# 547. Number of Provinces
# https://leetcode.com/problems/number-of-provinces/
# Topic: Graphs (DFS / Connected Components)

class Solution:
    def findCircleNum(self, isConnected: List[List[int]]) -> int:
        adj = [[] for i in range(len(isConnected))]

        for i in range(len(isConnected)):
            for j in range((len(isConnected))):
                if isConnected[i][j] == 1 and i != j:
                    adj[i].append(j)
                    adj[j].append(i)

        visited = [False] * len(isConnected)
        provinces = 0

        for i in range(len(isConnected)):
            if not visited[i]:
                provinces += 1

                stack = [i]
                visited[i] = True

                while stack:
                    u = stack.pop()
                    for v in adj[u]:
                        if not visited[v]:
                            visited[v] = True
                            stack.append(v)

        return provinces
